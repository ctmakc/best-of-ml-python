"""FastAPI server for the agent orchestration system."""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional, List
from datetime import datetime
import asyncio

from orchestrator import AgentOrchestrator
from loguru import logger

# Initialize FastAPI app
app = FastAPI(
    title="Multi-Agent Business Orchestrator",
    description="API for orchestrating AI agents to build businesses",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global orchestrator instance
orchestrator: Optional[AgentOrchestrator] = None


# Pydantic models
class MissionRequest(BaseModel):
    """Request model for creating a new mission."""
    goal: str = Field(..., description="Main business goal")
    description: Optional[str] = Field(None, description="Detailed description")
    target_audience: str = Field(..., description="Target audience")
    budget: Optional[float] = Field(None, description="Available budget", ge=0)
    timeline: Optional[str] = Field(None, description="Expected timeline")
    requirements: Optional[Dict[str, Any]] = Field(None, description="Additional requirements")


class MissionResponse(BaseModel):
    """Response model for mission operations."""
    mission_id: str
    status: str
    message: str


class StatusResponse(BaseModel):
    """Response model for status checks."""
    orchestrator_status: str
    current_mission: Optional[Dict[str, Any]]
    agents: Dict[str, Any]


# Lifecycle events
@app.on_event("startup")
async def startup_event():
    """Initialize the orchestrator on startup."""
    global orchestrator
    logger.info("Starting API server...")
    
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    logger.info("API server ready!")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    global orchestrator
    if orchestrator:
        await orchestrator.close()
    logger.info("API server shutdown complete")


# API endpoints
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "service": "Multi-Agent Business Orchestrator",
        "version": "1.0.0",
        "status": "operational",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.post("/mission/create", response_model=MissionResponse)
async def create_mission(
    mission: MissionRequest,
    background_tasks: BackgroundTasks
):
    """
    Create and execute a new business mission.
    
    This endpoint initiates a comprehensive business planning process
    involving multiple AI agents working in coordination.
    """
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrator not initialized")
    
    # Convert request to mission dict
    mission_dict = {
        "goal": mission.goal,
        "description": mission.description,
        "target_audience": mission.target_audience,
        "budget": mission.budget,
        "timeline": mission.timeline,
        "requirements": mission.requirements or {}
    }
    
    # Execute mission (this will take some time)
    try:
        # For now, execute synchronously - in production, use background tasks
        result = await orchestrator.execute_mission(mission_dict)
        
        return MissionResponse(
            mission_id=result["mission_id"],
            status=result["status"],
            message=f"Mission completed in {result.get('execution_time', 0):.2f} seconds"
        )
        
    except Exception as e:
        logger.error(f"Mission creation failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/mission/status", response_model=StatusResponse)
async def get_mission_status():
    """
    Get current mission status and agent states.
    """
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrator not initialized")
    
    try:
        status = await orchestrator.get_mission_status()
        return StatusResponse(
            orchestrator_status=status["status"],
            current_mission=status.get("current_mission"),
            agents=status.get("agents", {})
        )
    except Exception as e:
        logger.error(f"Failed to get status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/mission/history")
async def get_mission_history():
    """
    Get history of completed missions.
    """
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrator not initialized")
    
    return {
        "missions": orchestrator.mission_history,
        "total": len(orchestrator.mission_history)
    }


@app.get("/knowledge/stats")
async def get_knowledge_stats():
    """
    Get knowledge base statistics.
    """
    if not orchestrator:
        raise HTTPException(status_code=503, detail="Orchestrator not initialized")
    
    try:
        stats = await orchestrator.get_knowledge_stats()
        return stats
    except Exception as e:
        logger.error(f"Failed to get knowledge stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/agents")
async def list_agents():
    """
    List all available agents and their capabilities.
    """
    return {
        "agents": [
            {
                "id": "research",
                "name": "Research Specialist",
                "role": "market_research",
                "capabilities": [
                    "Market analysis",
                    "Competitive intelligence",
                    "Industry research",
                    "Target audience analysis"
                ]
            },
            {
                "id": "business_plan",
                "name": "Business Planner",
                "role": "business_planning",
                "capabilities": [
                    "Business plan creation",
                    "Financial modeling",
                    "Strategic planning",
                    "Revenue model design"
                ]
            },
            {
                "id": "marketing",
                "name": "Marketing Strategist",
                "role": "marketing",
                "capabilities": [
                    "Marketing strategy",
                    "Campaign planning",
                    "Content strategy",
                    "Social media planning"
                ]
            },
            {
                "id": "developer",
                "name": "Full-Stack Developer",
                "role": "development",
                "capabilities": [
                    "Technical architecture",
                    "Website specifications",
                    "MVP planning",
                    "Technology stack selection"
                ]
            },
            {
                "id": "analytics",
                "name": "Data Analyst",
                "role": "analytics",
                "capabilities": [
                    "KPI development",
                    "Analytics framework",
                    "Performance tracking",
                    "Metrics definition"
                ]
            }
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
