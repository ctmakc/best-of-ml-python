"""Base agent class for all specialized agents."""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from datetime import datetime
import asyncio
from loguru import logger

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain.prompts import ChatPromptTemplate
from langchain.schema import HumanMessage, SystemMessage

from config.settings import settings
from knowledge_base.kb_manager import KnowledgeBaseManager


class BaseAgent(ABC):
    """Base class for all agents in the system."""
    
    def __init__(
        self,
        agent_id: str,
        name: str,
        role: str,
        model: str = None,
        use_anthropic: bool = False
    ):
        self.agent_id = agent_id
        self.name = name
        self.role = role
        self.use_anthropic = use_anthropic
        
        # Initialize LLM
        if use_anthropic:
            self.llm = ChatAnthropic(
                model=model or settings.anthropic_model,
                anthropic_api_key=settings.anthropic_api_key,
                temperature=0.7
            )
        else:
            self.llm = ChatOpenAI(
                model=model or settings.default_model,
                openai_api_key=settings.openai_api_key,
                temperature=0.7
            )
        
        # Knowledge base
        self.kb = KnowledgeBaseManager()
        
        # Agent state
        self.status = "idle"
        self.current_task = None
        self.task_history: List[Dict[str, Any]] = []
        
        logger.info(f"Initialized agent: {self.name} ({self.agent_id})")
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """Get the system prompt for this agent."""
        pass
    
    async def execute_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a task assigned to this agent."""
        self.status = "working"
        self.current_task = task
        
        start_time = datetime.now()
        logger.info(f"{self.name} starting task: {task.get('description', 'N/A')}")
        
        try:
            # Retrieve relevant knowledge
            context = await self._get_relevant_context(task)
            
            # Process the task
            result = await self._process_task(task, context)
            
            # Store results in knowledge base
            await self._store_results(task, result)
            
            # Update task history
            execution_time = (datetime.now() - start_time).total_seconds()
            task_record = {
                "task_id": task.get("task_id"),
                "description": task.get("description"),
                "start_time": start_time.isoformat(),
                "execution_time": execution_time,
                "status": "completed",
                "result": result
            }
            self.task_history.append(task_record)
            
            self.status = "idle"
            self.current_task = None
            
            logger.info(f"{self.name} completed task in {execution_time:.2f}s")
            
            return {
                "agent_id": self.agent_id,
                "agent_name": self.name,
                "task_id": task.get("task_id"),
                "status": "success",
                "result": result,
                "execution_time": execution_time
            }
            
        except Exception as e:
            logger.error(f"{self.name} failed task: {str(e)}")
            self.status = "error"
            
            return {
                "agent_id": self.agent_id,
                "agent_name": self.name,
                "task_id": task.get("task_id"),
                "status": "error",
                "error": str(e),
                "execution_time": (datetime.now() - start_time).total_seconds()
            }
    
    async def _get_relevant_context(self, task: Dict[str, Any]) -> str:
        """Retrieve relevant information from knowledge base."""
        query = task.get("description", "") + " " + task.get("requirements", "")
        
        results = await self.kb.search(
            query=query,
            top_k=settings.top_k_results,
            filter_metadata={"agent_type": self.role}
        )
        
        if not results:
            return "No relevant context found."
        
        context_parts = []
        for i, result in enumerate(results, 1):
            context_parts.append(
                f"[Context {i}]:\n{result['content']}\n"
                f"Source: {result['metadata'].get('source', 'Unknown')}\n"
            )
        
        return "\n".join(context_parts)
    
    async def _process_task(self, task: Dict[str, Any], context: str) -> Dict[str, Any]:
        """Process the task using LLM."""
        system_prompt = self.get_system_prompt()
        
        task_description = task.get("description", "")
        requirements = task.get("requirements", "")
        dependencies = task.get("dependencies", {})
        
        # Build the prompt
        prompt = f"""
You are {self.name}, a {self.role}.

TASK:
{task_description}

REQUIREMENTS:
{requirements}

RELEVANT CONTEXT FROM KNOWLEDGE BASE:
{context}

DEPENDENCIES FROM OTHER AGENTS:
{self._format_dependencies(dependencies)}

Please complete this task according to your role and expertise.
Provide a comprehensive and actionable result.
"""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=prompt)
        ]
        
        response = await self.llm.ainvoke(messages)
        
        return {
            "output": response.content,
            "agent_type": self.role,
            "timestamp": datetime.now().isoformat()
        }
    
    def _format_dependencies(self, dependencies: Dict[str, Any]) -> str:
        """Format dependency information."""
        if not dependencies:
            return "No dependencies."
        
        formatted = []
        for agent_name, data in dependencies.items():
            formatted.append(f"\n{agent_name}:")
            formatted.append(f"  {data.get('result', {}).get('output', 'N/A')}")
        
        return "\n".join(formatted)
    
    async def _store_results(self, task: Dict[str, Any], result: Dict[str, Any]):
        """Store task results in knowledge base."""
        content = f"""
Task: {task.get('description', 'N/A')}
Agent: {self.name} ({self.role})
Result: {result.get('output', 'N/A')}
"""
        
        metadata = {
            "agent_id": self.agent_id,
            "agent_name": self.name,
            "agent_type": self.role,
            "task_id": task.get("task_id"),
            "timestamp": datetime.now().isoformat(),
            "source": "agent_execution"
        }
        
        await self.kb.add_document(content, metadata)
    
    async def communicate(self, target_agent: 'BaseAgent', message: Dict[str, Any]) -> Dict[str, Any]:
        """Send a message to another agent."""
        logger.info(f"{self.name} -> {target_agent.name}: {message.get('type', 'message')}")
        
        # Process communication through the target agent
        response = await target_agent.receive_message(self, message)
        
        return response
    
    async def receive_message(self, sender: 'BaseAgent', message: Dict[str, Any]) -> Dict[str, Any]:
        """Receive and process a message from another agent."""
        logger.info(f"{self.name} received message from {sender.name}")
        
        # Default implementation - can be overridden by specific agents
        return {
            "status": "acknowledged",
            "from": self.name,
            "message": f"Received your message about: {message.get('subject', 'N/A')}"
        }
    
    def get_status(self) -> Dict[str, Any]:
        """Get current agent status."""
        return {
            "agent_id": self.agent_id,
            "name": self.name,
            "role": self.role,
            "status": self.status,
            "current_task": self.current_task,
            "completed_tasks": len(self.task_history)
        }
