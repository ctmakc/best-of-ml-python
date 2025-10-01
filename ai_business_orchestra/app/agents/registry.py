"""
Реестр агентов для управления всеми агентами в системе
"""

import asyncio
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime

from .base_agent import BaseAgent
from .research_agent import ResearchAgent
from .business_analyst_agent import BusinessAnalystAgent
from .marketing_agent import MarketingAgent
from .developer_agent import DeveloperAgent
from .content_agent import ContentAgent
from ..models import AgentTask, AgentResult, AgentType

logger = logging.getLogger(__name__)

class AgentRegistry:
    """
    Реестр для управления всеми агентами в системе
    """
    
    def __init__(self):
        self.agents: Dict[str, BaseAgent] = {}
        self.agent_types: Dict[AgentType, List[BaseAgent]] = {}
        self.is_initialized = False
    
    async def initialize(self):
        """
        Инициализация всех агентов
        """
        if self.is_initialized:
            return
        
        # Создаем экземпляры всех агентов
        agents_to_register = [
            ResearchAgent(),
            BusinessAnalystAgent(),
            MarketingAgent(),
            DeveloperAgent(),
            ContentAgent()
        ]
        
        # Регистрируем агентов
        for agent in agents_to_register:
            await self.register_agent(agent)
        
        self.is_initialized = True
        logger.info(f"Инициализировано {len(self.agents)} агентов")
    
    async def register_agent(self, agent: BaseAgent):
        """
        Регистрация нового агента
        """
        self.agents[agent.agent_id] = agent
        
        # Добавляем в группу по типу
        if agent.agent_type not in self.agent_types:
            self.agent_types[agent.agent_type] = []
        self.agent_types[agent.agent_type].append(agent)
        
        logger.info(f"Зарегистрирован агент: {agent.name} ({agent.agent_id})")
    
    async def get_agent(self, agent_id: str) -> Optional[BaseAgent]:
        """
        Получение агента по ID
        """
        return self.agents.get(agent_id)
    
    async def get_agents_by_type(self, agent_type: AgentType) -> List[BaseAgent]:
        """
        Получение всех агентов определенного типа
        """
        return self.agent_types.get(agent_type, [])
    
    async def get_available_agent(self, agent_type: AgentType) -> Optional[BaseAgent]:
        """
        Получение свободного агента определенного типа
        """
        agents = await self.get_agents_by_type(agent_type)
        for agent in agents:
            if not agent.is_busy:
                return agent
        return None
    
    async def execute_task(self, task: AgentTask) -> AgentResult:
        """
        Выполнение задачи подходящим агентом
        """
        # Находим свободного агента нужного типа
        agent = await self.get_available_agent(task.agent_type)
        
        if not agent:
            # Если нет свободных агентов, ждем
            logger.warning(f"Нет свободных агентов типа {task.agent_type.value}, ожидаем...")
            await self._wait_for_available_agent(task.agent_type)
            agent = await self.get_available_agent(task.agent_type)
        
        if not agent:
            raise RuntimeError(f"Не удалось найти агента типа {task.agent_type.value}")
        
        # Выполняем задачу
        logger.info(f"Назначаем задачу {task.task_id} агенту {agent.name}")
        return await agent.execute_task(task)
    
    async def _wait_for_available_agent(self, agent_type: AgentType, timeout: int = 300):
        """
        Ожидание освобождения агента
        """
        start_time = datetime.now()
        while (datetime.now() - start_time).seconds < timeout:
            agent = await self.get_available_agent(agent_type)
            if agent:
                return
            await asyncio.sleep(1)
        
        raise TimeoutError(f"Таймаут ожидания агента типа {agent_type.value}")
    
    async def list_agents(self) -> List[Dict[str, Any]]:
        """
        Получение списка всех агентов с их статусами
        """
        agents_info = []
        for agent in self.agents.values():
            agents_info.append(agent.get_status())
        return agents_info
    
    async def get_agent_status(self, agent_id: str) -> Optional[Dict[str, Any]]:
        """
        Получение статуса конкретного агента
        """
        agent = await self.get_agent(agent_id)
        if agent:
            return agent.get_status()
        return None
    
    async def get_system_stats(self) -> Dict[str, Any]:
        """
        Получение статистики системы агентов
        """
        total_agents = len(self.agents)
        busy_agents = sum(1 for agent in self.agents.values() if agent.is_busy)
        free_agents = total_agents - busy_agents
        
        agents_by_type = {}
        for agent_type, agents in self.agent_types.items():
            agents_by_type[agent_type.value] = {
                "total": len(agents),
                "busy": sum(1 for agent in agents if agent.is_busy),
                "free": sum(1 for agent in agents if not agent.is_busy)
            }
        
        return {
            "total_agents": total_agents,
            "busy_agents": busy_agents,
            "free_agents": free_agents,
            "agents_by_type": agents_by_type,
            "timestamp": datetime.now().isoformat()
        }
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Проверка здоровья всех агентов
        """
        healthy_agents = 0
        unhealthy_agents = 0
        agent_healths = {}
        
        for agent_id, agent in self.agents.items():
            try:
                health = await agent.health_check()
                agent_healths[agent_id] = health
                if health.get("status") == "healthy":
                    healthy_agents += 1
                else:
                    unhealthy_agents += 1
            except Exception as e:
                agent_healths[agent_id] = {
                    "status": "unhealthy",
                    "error": str(e)
                }
                unhealthy_agents += 1
        
        return {
            "status": "healthy" if unhealthy_agents == 0 else "degraded",
            "healthy_agents": healthy_agents,
            "unhealthy_agents": unhealthy_agents,
            "total_agents": len(self.agents),
            "agent_details": agent_healths,
            "timestamp": datetime.now().isoformat()
        }
    
    async def shutdown(self):
        """
        Корректное завершение работы всех агентов
        """
        logger.info("Завершение работы агентов...")
        
        # Ждем завершения всех активных задач
        max_wait_time = 60  # секунд
        start_time = datetime.now()
        
        while any(agent.is_busy for agent in self.agents.values()):
            if (datetime.now() - start_time).seconds > max_wait_time:
                logger.warning("Таймаут ожидания завершения задач агентов")
                break
            await asyncio.sleep(1)
        
        logger.info("Все агенты завершили работу")
        self.is_initialized = False