"""
Главный модуль FastAPI приложения для AI Business Orchestra
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional, Any
import uuid
from datetime import datetime

from .conductor import ConductorAgent
from .agents import AgentRegistry
from .knowledge_base import KnowledgeBase
from .models import BusinessRequest, TaskStatus, BusinessResult

app = FastAPI(
    title="AI Business Orchestra",
    description="Система оркестрации ИИ-агентов для автоматизации бизнес-процессов",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Глобальные компоненты
conductor = ConductorAgent()
agent_registry = AgentRegistry()
knowledge_base = KnowledgeBase()

@app.on_event("startup")
async def startup_event():
    """Инициализация системы при запуске"""
    await knowledge_base.initialize()
    await agent_registry.initialize()
    await conductor.initialize(agent_registry, knowledge_base)

@app.get("/")
async def root():
    """Корневой эндпоинт"""
    return {
        "message": "AI Business Orchestra API",
        "version": "1.0.0",
        "status": "running"
    }

@app.post("/business/create", response_model=Dict[str, Any])
async def create_business(request: BusinessRequest, background_tasks: BackgroundTasks):
    """
    Создание нового бизнеса с помощью оркестра агентов
    """
    try:
        # Генерируем уникальный ID задачи
        task_id = str(uuid.uuid4())
        
        # Запускаем оркестрацию в фоновом режиме
        background_tasks.add_task(
            conductor.orchestrate_business_creation,
            task_id,
            request
        )
        
        return {
            "task_id": task_id,
            "status": "started",
            "message": "Создание бизнеса запущено",
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/business/{task_id}/status", response_model=TaskStatus)
async def get_business_status(task_id: str):
    """
    Получение статуса создания бизнеса
    """
    try:
        status = await conductor.get_task_status(task_id)
        if not status:
            raise HTTPException(status_code=404, detail="Задача не найдена")
        return status
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/business/{task_id}/result", response_model=BusinessResult)
async def get_business_result(task_id: str):
    """
    Получение результата создания бизнеса
    """
    try:
        result = await conductor.get_task_result(task_id)
        if not result:
            raise HTTPException(status_code=404, detail="Результат не найден")
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/agents", response_model=List[Dict[str, Any]])
async def list_agents():
    """
    Получение списка доступных агентов
    """
    try:
        agents = await agent_registry.list_agents()
        return agents
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/agents/{agent_id}/status")
async def get_agent_status(agent_id: str):
    """
    Получение статуса конкретного агента
    """
    try:
        status = await agent_registry.get_agent_status(agent_id)
        if not status:
            raise HTTPException(status_code=404, detail="Агент не найден")
        return status
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/knowledge/search")
async def search_knowledge(query: str, limit: int = 10):
    """
    Поиск в базе знаний
    """
    try:
        results = await knowledge_base.search(query, limit)
        return {"query": query, "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """
    Проверка здоровья системы
    """
    try:
        # Проверяем состояние всех компонентов
        conductor_health = await conductor.health_check()
        agents_health = await agent_registry.health_check()
        kb_health = await knowledge_base.health_check()
        
        return {
            "status": "healthy",
            "components": {
                "conductor": conductor_health,
                "agents": agents_health,
                "knowledge_base": kb_health
            },
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }

@app.websocket("/ws/{task_id}")
async def websocket_endpoint(websocket, task_id: str):
    """
    WebSocket для получения обновлений в реальном времени
    """
    await websocket.accept()
    try:
        async for update in conductor.get_task_updates(task_id):
            await websocket.send_json(update)
    except Exception as e:
        await websocket.send_json({"error": str(e)})
    finally:
        await websocket.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)