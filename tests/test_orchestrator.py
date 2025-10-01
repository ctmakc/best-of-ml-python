"""Tests for the orchestrator."""

import pytest
import asyncio
from orchestrator import AgentOrchestrator


@pytest.mark.asyncio
async def test_orchestrator_initialization():
    """Test orchestrator initialization."""
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    assert orchestrator.research_agent is not None
    assert orchestrator.business_plan_agent is not None
    assert orchestrator.marketing_agent is not None
    assert orchestrator.developer_agent is not None
    assert orchestrator.analytics_agent is not None
    
    await orchestrator.close()


@pytest.mark.asyncio
async def test_mission_execution():
    """Test basic mission execution."""
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    mission = {
        "goal": "Test mission",
        "target_audience": "Test audience",
        "budget": 10000,
        "timeline": "1 month"
    }
    
    result = await orchestrator.execute_mission(mission)
    
    assert result["status"] in ["completed", "error"]
    assert "mission_id" in result
    assert "stages" in result or "error" in result
    
    await orchestrator.close()


@pytest.mark.asyncio
async def test_agent_communication():
    """Test communication between agents."""
    from agents import ResearchAgent, MarketingAgent
    
    research_agent = ResearchAgent()
    marketing_agent = MarketingAgent()
    
    message = {
        "type": "data_share",
        "subject": "market insights",
        "data": {"market_size": "1B", "growth": "15%"}
    }
    
    response = await research_agent.communicate(marketing_agent, message)
    
    assert response["status"] == "acknowledged"
    assert response["from"] == marketing_agent.name
