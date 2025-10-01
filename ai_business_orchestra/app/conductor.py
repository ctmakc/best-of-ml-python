"""
Центральный оркестратор (Conductor Agent) для управления всеми агентами
"""

import asyncio
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any, AsyncGenerator
import logging
from dataclasses import dataclass, field

from .models import (
    BusinessRequest, TaskStatus, TaskStatusEnum, AgentTask, 
    AgentType, BusinessResult, AgentResult
)
from .agents import AgentRegistry
from .knowledge_base import KnowledgeBase

logger = logging.getLogger(__name__)

@dataclass
class TaskContext:
    """Контекст выполнения задачи"""
    task_id: str
    request: BusinessRequest
    status: TaskStatusEnum = TaskStatusEnum.PENDING
    progress: float = 0.0
    current_stage: Optional[str] = None
    active_agents: List[str] = field(default_factory=list)
    completed_stages: List[str] = field(default_factory=list)
    agent_results: Dict[str, AgentResult] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    error_message: Optional[str] = None

class ConductorAgent:
    """
    Центральный оркестратор, который координирует работу всех агентов
    """
    
    def __init__(self):
        self.agent_registry: Optional[AgentRegistry] = None
        self.knowledge_base: Optional[KnowledgeBase] = None
        self.active_tasks: Dict[str, TaskContext] = {}
        self.task_queue = asyncio.Queue()
        self.is_running = False
        
    async def initialize(self, agent_registry: AgentRegistry, knowledge_base: KnowledgeBase):
        """Инициализация оркестратора"""
        self.agent_registry = agent_registry
        self.knowledge_base = knowledge_base
        self.is_running = True
        
        # Запускаем фоновый процесс обработки задач
        asyncio.create_task(self._process_tasks())
        logger.info("Conductor Agent инициализирован")
    
    async def orchestrate_business_creation(self, task_id: str, request: BusinessRequest):
        """
        Главная функция оркестрации создания бизнеса
        """
        logger.info(f"Начинаем создание бизнеса для задачи {task_id}")
        
        # Создаем контекст задачи
        context = TaskContext(task_id=task_id, request=request)
        self.active_tasks[task_id] = context
        
        try:
            # Обновляем статус
            await self._update_task_status(task_id, TaskStatusEnum.IN_PROGRESS, "Планирование")
            
            # Этап 1: Исследование рынка
            await self._execute_stage(task_id, "market_research", [
                AgentTask(
                    task_id=f"{task_id}_research",
                    agent_type=AgentType.RESEARCH,
                    instruction=f"Проведи исследование рынка для бизнеса в сфере {request.industry}",
                    context={"business_request": request.dict()},
                    priority=10
                )
            ])
            
            # Этап 2: Создание бизнес-плана
            await self._execute_stage(task_id, "business_plan", [
                AgentTask(
                    task_id=f"{task_id}_business_plan",
                    agent_type=AgentType.BUSINESS_ANALYST,
                    instruction="Создай детальный бизнес-план на основе исследования рынка",
                    context={"market_research": context.agent_results.get("research", {})},
                    dependencies=[f"{task_id}_research"],
                    priority=9
                )
            ])
            
            # Этап 3: Маркетинговая стратегия
            await self._execute_stage(task_id, "marketing_strategy", [
                AgentTask(
                    task_id=f"{task_id}_marketing",
                    agent_type=AgentType.MARKETING,
                    instruction="Разработай маркетинговую стратегию и план продвижения",
                    context={
                        "business_plan": context.agent_results.get("business_analyst", {}),
                        "market_research": context.agent_results.get("research", {})
                    },
                    dependencies=[f"{task_id}_business_plan"],
                    priority=8
                )
            ])
            
            # Этап 4: Техническая реализация
            await self._execute_stage(task_id, "technical_development", [
                AgentTask(
                    task_id=f"{task_id}_development",
                    agent_type=AgentType.DEVELOPER,
                    instruction="Создай техническую архитектуру и веб-сайт",
                    context={
                        "business_plan": context.agent_results.get("business_analyst", {}),
                        "marketing_strategy": context.agent_results.get("marketing", {})
                    },
                    dependencies=[f"{task_id}_marketing"],
                    priority=7
                )
            ])
            
            # Этап 5: Создание контента
            await self._execute_stage(task_id, "content_creation", [
                AgentTask(
                    task_id=f"{task_id}_content",
                    agent_type=AgentType.CONTENT,
                    instruction="Создай контент для сайта и маркетинговых материалов",
                    context={
                        "marketing_strategy": context.agent_results.get("marketing", {}),
                        "technical_spec": context.agent_results.get("developer", {})
                    },
                    dependencies=[f"{task_id}_development"],
                    priority=6
                )
            ])
            
            # Завершаем задачу
            await self._finalize_task(task_id)
            
        except Exception as e:
            logger.error(f"Ошибка при создании бизнеса {task_id}: {str(e)}")
            await self._update_task_status(task_id, TaskStatusEnum.FAILED, error_message=str(e))
    
    async def _execute_stage(self, task_id: str, stage_name: str, agent_tasks: List[AgentTask]):
        """Выполнение этапа с агентами"""
        context = self.active_tasks[task_id]
        context.current_stage = stage_name
        context.updated_at = datetime.now()
        
        logger.info(f"Выполняем этап {stage_name} для задачи {task_id}")
        
        # Запускаем агентов параллельно
        tasks = []
        for agent_task in agent_tasks:
            context.active_agents.append(agent_task.agent_type.value)
            task = asyncio.create_task(
                self.agent_registry.execute_task(agent_task)
            )
            tasks.append(task)
        
        # Ждем завершения всех агентов
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Обрабатываем результаты
        for i, result in enumerate(results):
            agent_task = agent_tasks[i]
            if isinstance(result, Exception):
                logger.error(f"Ошибка агента {agent_task.agent_type}: {str(result)}")
                context.error_message = str(result)
            else:
                context.agent_results[agent_task.agent_type.value] = result
                # Сохраняем результат в базу знаний
                await self._save_to_knowledge_base(task_id, agent_task.agent_type, result)
        
        # Обновляем прогресс
        context.completed_stages.append(stage_name)
        context.active_agents.clear()
        context.progress = len(context.completed_stages) * 20  # 5 этапов = 100%
        context.updated_at = datetime.now()
        
        logger.info(f"Этап {stage_name} завершен для задачи {task_id}")
    
    async def _finalize_task(self, task_id: str):
        """Финализация задачи"""
        context = self.active_tasks[task_id]
        
        # Создаем итоговый результат
        result = BusinessResult(
            task_id=task_id,
            business_request=context.request,
            created_at=context.created_at,
            completed_at=datetime.now()
        )
        
        # Заполняем результаты от агентов
        if "research" in context.agent_results:
            result.market_research = context.agent_results["research"].result
        
        if "business_analyst" in context.agent_results:
            result.business_plan = context.agent_results["business_analyst"].result
        
        if "marketing" in context.agent_results:
            result.marketing_strategy = context.agent_results["marketing"].result
        
        if "developer" in context.agent_results:
            result.technical_spec = context.agent_results["developer"].result
            result.website_url = context.agent_results["developer"].result.get("website_url")
        
        if "content" in context.agent_results:
            result.created_files.extend(context.agent_results["content"].artifacts)
        
        # Сохраняем результат
        await self.knowledge_base.store_business_result(result)
        
        # Обновляем статус
        await self._update_task_status(task_id, TaskStatusEnum.COMPLETED, "Завершено")
        context.progress = 100.0
        
        logger.info(f"Задача {task_id} успешно завершена")
    
    async def _update_task_status(self, task_id: str, status: TaskStatusEnum, 
                                stage: Optional[str] = None, error_message: Optional[str] = None):
        """Обновление статуса задачи"""
        if task_id in self.active_tasks:
            context = self.active_tasks[task_id]
            context.status = status
            context.updated_at = datetime.now()
            if stage:
                context.current_stage = stage
            if error_message:
                context.error_message = error_message
    
    async def _save_to_knowledge_base(self, task_id: str, agent_type: AgentType, result: AgentResult):
        """Сохранение результата агента в базу знаний"""
        try:
            await self.knowledge_base.store_agent_result(task_id, agent_type, result)
        except Exception as e:
            logger.error(f"Ошибка сохранения в базу знаний: {str(e)}")
    
    async def get_task_status(self, task_id: str) -> Optional[TaskStatus]:
        """Получение статуса задачи"""
        if task_id not in self.active_tasks:
            return None
        
        context = self.active_tasks[task_id]
        return TaskStatus(
            task_id=task_id,
            status=context.status,
            progress=context.progress,
            current_stage=context.current_stage,
            active_agents=context.active_agents.copy(),
            completed_stages=context.completed_stages.copy(),
            created_at=context.created_at,
            updated_at=context.updated_at,
            error_message=context.error_message
        )
    
    async def get_task_result(self, task_id: str) -> Optional[BusinessResult]:
        """Получение результата задачи"""
        return await self.knowledge_base.get_business_result(task_id)
    
    async def get_task_updates(self, task_id: str) -> AsyncGenerator[Dict[str, Any], None]:
        """Генератор обновлений задачи для WebSocket"""
        while task_id in self.active_tasks:
            status = await self.get_task_status(task_id)
            if status:
                yield status.dict()
            
            if status and status.status in [TaskStatusEnum.COMPLETED, TaskStatusEnum.FAILED]:
                break
                
            await asyncio.sleep(1)  # Обновления каждую секунду
    
    async def _process_tasks(self):
        """Фоновый процесс обработки очереди задач"""
        while self.is_running:
            try:
                # Здесь можно добавить логику обработки очереди задач
                await asyncio.sleep(1)
            except Exception as e:
                logger.error(f"Ошибка в процессе обработки задач: {str(e)}")
    
    async def health_check(self) -> Dict[str, Any]:
        """Проверка здоровья оркестратора"""
        return {
            "status": "healthy" if self.is_running else "unhealthy",
            "active_tasks": len(self.active_tasks),
            "uptime": datetime.now().isoformat()
        }