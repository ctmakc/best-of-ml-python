"""Main orchestrator for managing and coordinating multiple agents."""

from typing import Dict, Any, List, Optional
import asyncio
from datetime import datetime
from loguru import logger

from agents import (
    ResearchAgent,
    BusinessPlanAgent,
    MarketingAgent,
    DeveloperAgent,
    AnalyticsAgent
)
from knowledge_base import KnowledgeBaseManager


class AgentOrchestrator:
    """Orchestrates multiple agents to accomplish complex business tasks."""
    
    def __init__(self):
        # Initialize agents
        self.research_agent = ResearchAgent()
        self.business_plan_agent = BusinessPlanAgent()
        self.marketing_agent = MarketingAgent()
        self.developer_agent = DeveloperAgent()
        self.analytics_agent = AnalyticsAgent()
        
        self.agents = {
            "research": self.research_agent,
            "business_plan": self.business_plan_agent,
            "marketing": self.marketing_agent,
            "developer": self.developer_agent,
            "analytics": self.analytics_agent,
        }
        
        # Knowledge base
        self.kb = KnowledgeBaseManager()
        
        # Orchestrator state
        self.current_mission = None
        self.mission_history = []
        
        logger.info("Agent Orchestrator initialized with 5 specialized agents")
    
    async def initialize(self):
        """Initialize the orchestrator and all components."""
        await self.kb.initialize()
        logger.info("Orchestrator fully initialized")
    
    async def execute_mission(self, mission: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a high-level business mission using multiple agents.
        
        Args:
            mission: Dictionary containing:
                - goal: Main business goal (e.g., "Create online programming school")
                - description: Detailed description
                - target_audience: Who is this for
                - budget: Available budget (optional)
                - timeline: Expected timeline (optional)
                - requirements: Specific requirements (optional)
        
        Returns:
            Complete results from all agents with integrated outputs
        """
        self.current_mission = mission
        mission_id = f"mission_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        logger.info(f"Starting mission: {mission.get('goal', 'Unnamed mission')}")
        logger.info(f"Mission ID: {mission_id}")
        
        start_time = datetime.now()
        results = {
            "mission_id": mission_id,
            "goal": mission.get("goal"),
            "start_time": start_time.isoformat(),
            "stages": {}
        }
        
        try:
            # STAGE 1: Market Research (Parallel tasks)
            logger.info("=" * 60)
            logger.info("STAGE 1: Market Research")
            logger.info("=" * 60)
            
            research_tasks = await self._execute_research_stage(mission)
            results["stages"]["research"] = research_tasks
            
            # STAGE 2: Business Planning (Uses research results)
            logger.info("\n" + "=" * 60)
            logger.info("STAGE 2: Business Planning")
            logger.info("=" * 60)
            
            business_plan = await self._execute_business_planning_stage(
                mission, research_tasks
            )
            results["stages"]["business_plan"] = business_plan
            
            # STAGE 3: Strategy Development (Parallel: Marketing + Analytics + Dev)
            logger.info("\n" + "=" * 60)
            logger.info("STAGE 3: Strategy Development (Parallel)")
            logger.info("=" * 60)
            
            strategies = await self._execute_strategy_stage(
                mission, research_tasks, business_plan
            )
            results["stages"]["strategies"] = strategies
            
            # STAGE 4: Implementation Planning
            logger.info("\n" + "=" * 60)
            logger.info("STAGE 4: Implementation Planning")
            logger.info("=" * 60)
            
            implementation = await self._execute_implementation_stage(
                mission, business_plan, strategies
            )
            results["stages"]["implementation"] = implementation
            
            # Calculate total execution time
            execution_time = (datetime.now() - start_time).total_seconds()
            results["execution_time"] = execution_time
            results["status"] = "completed"
            results["end_time"] = datetime.now().isoformat()
            
            logger.info("\n" + "=" * 60)
            logger.info(f"Mission completed in {execution_time:.2f} seconds")
            logger.info("=" * 60)
            
            # Store mission summary in knowledge base
            await self._store_mission_summary(mission_id, mission, results)
            
            # Add to history
            self.mission_history.append({
                "mission_id": mission_id,
                "goal": mission.get("goal"),
                "timestamp": start_time.isoformat(),
                "status": "completed"
            })
            
            self.current_mission = None
            
            return results
            
        except Exception as e:
            logger.error(f"Mission failed: {e}")
            results["status"] = "failed"
            results["error"] = str(e)
            results["execution_time"] = (datetime.now() - start_time).total_seconds()
            return results
    
    async def _execute_research_stage(self, mission: Dict[str, Any]) -> Dict[str, Any]:
        """Execute market research stage with parallel tasks."""
        goal = mission.get("goal", "")
        target_audience = mission.get("target_audience", "general audience")
        
        # Extract industry/market from goal
        industry = self._extract_industry(goal)
        
        logger.info(f"Conducting research for: {industry}")
        
        # Execute research tasks in parallel
        tasks = [
            self.research_agent.execute_task({
                "task_id": "market_analysis",
                "description": f"Analyze the {industry} market",
                "requirements": f"""
                Target audience: {target_audience}
                
                Provide comprehensive market analysis including:
                - Market size and growth
                - Key trends
                - Customer segments
                - Market opportunities
                """
            }),
            self.research_agent.execute_task({
                "task_id": "competitive_analysis",
                "description": f"Identify and analyze competitors in {industry}",
                "requirements": """
                - Identify top 5-7 competitors
                - Analyze their offerings
                - Identify market gaps
                - Competitive advantages analysis
                """
            })
        ]
        
        results = await asyncio.gather(*tasks)
        
        return {
            "market_analysis": results[0],
            "competitive_analysis": results[1]
        }
    
    async def _execute_business_planning_stage(
        self,
        mission: Dict[str, Any],
        research: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute business planning stage."""
        goal = mission.get("goal", "")
        budget = mission.get("budget")
        
        logger.info("Creating comprehensive business plan")
        
        # Create business plan using research insights
        business_plan = await self.business_plan_agent.execute_task({
            "task_id": "comprehensive_business_plan",
            "description": f"Create business plan for: {goal}",
            "requirements": f"""
            Budget: ${budget:,.2f if budget else 'TBD'}
            Timeline: {mission.get('timeline', 'TBD')}
            
            Create a comprehensive, actionable business plan.
            """,
            "dependencies": {
                "market_research": research.get("market_analysis"),
                "competitive_analysis": research.get("competitive_analysis")
            }
        })
        
        return business_plan
    
    async def _execute_strategy_stage(
        self,
        mission: Dict[str, Any],
        research: Dict[str, Any],
        business_plan: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute strategy development stage (parallel execution)."""
        goal = mission.get("goal", "")
        target_audience = mission.get("target_audience", {})
        budget = mission.get("budget")
        
        logger.info("Developing strategies in parallel (Marketing, Analytics, Development)")
        
        # Execute strategy tasks in parallel
        tasks = [
            # Marketing strategy
            self.marketing_agent.execute_task({
                "task_id": "marketing_strategy",
                "description": f"Create marketing strategy for: {goal}",
                "requirements": f"""
                Target audience: {target_audience}
                Marketing budget: ${(budget * 0.3) if budget else 'TBD'}
                
                Develop comprehensive marketing strategy.
                """,
                "dependencies": {
                    "business_plan": business_plan,
                    "market_research": research
                }
            }),
            
            # Analytics framework
            self.analytics_agent.execute_task({
                "task_id": "analytics_framework",
                "description": f"Create analytics framework for: {goal}",
                "requirements": """
                Define KPIs, metrics, and tracking requirements.
                """,
                "dependencies": {
                    "business_plan": business_plan
                }
            }),
            
            # Development specifications
            self.developer_agent.execute_task({
                "task_id": "technical_architecture",
                "description": f"Create technical specifications for: {goal}",
                "requirements": """
                Design system architecture and technical implementation plan.
                """,
                "dependencies": {
                    "business_plan": business_plan
                }
            })
        ]
        
        results = await asyncio.gather(*tasks)
        
        return {
            "marketing": results[0],
            "analytics": results[1],
            "technical": results[2]
        }
    
    async def _execute_implementation_stage(
        self,
        mission: Dict[str, Any],
        business_plan: Dict[str, Any],
        strategies: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute implementation planning stage."""
        logger.info("Creating implementation roadmap")
        
        # Create integrated implementation plan
        implementation_task = {
            "task_id": "implementation_roadmap",
            "description": "Create integrated implementation roadmap",
            "requirements": """
            Create a comprehensive implementation plan that integrates all strategies:
            
            1. PHASE 1: Foundation (Weeks 1-4)
            2. PHASE 2: Development (Weeks 5-8)
            3. PHASE 3: Launch Preparation (Weeks 9-10)
            4. PHASE 4: Launch & Scale (Week 11+)
            
            For each phase, specify:
            - Key tasks and milestones
            - Responsible parties
            - Dependencies
            - Success criteria
            - Budget allocation
            """,
            "dependencies": {
                "business_plan": business_plan,
                "marketing_strategy": strategies.get("marketing"),
                "analytics_framework": strategies.get("analytics"),
                "technical_plan": strategies.get("technical")
            }
        }
        
        # Use business plan agent for integration
        roadmap = await self.business_plan_agent.execute_task(implementation_task)
        
        return roadmap
    
    def _extract_industry(self, goal: str) -> str:
        """Extract industry/market type from goal description."""
        # Simple extraction - can be enhanced with NLP
        goal_lower = goal.lower()
        
        industries = {
            "образование": "online education",
            "школа": "online education",
            "обучение": "training/education",
            "магазин": "e-commerce",
            "маркетплейс": "marketplace",
            "сервис": "service platform",
            "приложение": "software/app",
        }
        
        for keyword, industry in industries.items():
            if keyword in goal_lower:
                return industry
        
        return "general business"
    
    async def _store_mission_summary(
        self,
        mission_id: str,
        mission: Dict[str, Any],
        results: Dict[str, Any]
    ):
        """Store mission summary in knowledge base."""
        summary = f"""
MISSION SUMMARY
Mission ID: {mission_id}
Goal: {mission.get('goal')}
Status: {results.get('status')}
Execution Time: {results.get('execution_time', 0):.2f} seconds

STAGES COMPLETED:
- Market Research
- Business Planning
- Strategy Development
- Implementation Planning

This mission involved coordination of 5 specialized agents working in parallel
to create a comprehensive business launch plan.
"""
        
        metadata = {
            "type": "mission_summary",
            "mission_id": mission_id,
            "goal": mission.get("goal"),
            "timestamp": datetime.now().isoformat(),
            "status": results.get("status")
        }
        
        await self.kb.add_document(summary, metadata)
    
    async def get_mission_status(self) -> Dict[str, Any]:
        """Get current mission status."""
        if not self.current_mission:
            return {"status": "idle", "current_mission": None}
        
        agent_statuses = {}
        for name, agent in self.agents.items():
            agent_statuses[name] = agent.get_status()
        
        return {
            "status": "active",
            "current_mission": self.current_mission,
            "agents": agent_statuses
        }
    
    async def get_knowledge_stats(self) -> Dict[str, Any]:
        """Get knowledge base statistics."""
        return await self.kb.get_statistics()
    
    async def close(self):
        """Cleanup resources."""
        await self.kb.close()
        logger.info("Orchestrator shutdown complete")
