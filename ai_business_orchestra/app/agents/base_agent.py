"""
Базовый класс для всех агентов
"""

import asyncio
import logging
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, Any, List, Optional
import openai
from ..models import AgentTask, AgentResult, TaskStatusEnum, AgentType

logger = logging.getLogger(__name__)

class BaseAgent(ABC):
    """
    Базовый класс для всех агентов в системе
    """
    
    def __init__(self, agent_id: str, agent_type: AgentType, name: str, description: str):
        self.agent_id = agent_id
        self.agent_type = agent_type
        self.name = name
        self.description = description
        self.is_busy = False
        self.current_task: Optional[AgentTask] = None
        self.capabilities: List[str] = []
        self.tools: List[str] = []
        
        # Настройки OpenAI
        self.openai_client = openai.AsyncOpenAI()
        self.model = "gpt-4"
        self.max_tokens = 4000
        self.temperature = 0.7
    
    async def execute_task(self, task: AgentTask) -> AgentResult:
        """
        Выполнение задачи агентом
        """
        if self.is_busy:
            raise RuntimeError(f"Агент {self.agent_id} уже занят")
        
        self.is_busy = True
        self.current_task = task
        start_time = datetime.now()
        
        try:
            logger.info(f"Агент {self.name} начинает выполнение задачи {task.task_id}")
            
            # Выполняем основную логику агента
            result_data = await self._execute_core_logic(task)
            
            # Создаем результат
            execution_time = (datetime.now() - start_time).total_seconds()
            result = AgentResult(
                task_id=task.task_id,
                agent_type=self.agent_type,
                status=TaskStatusEnum.COMPLETED,
                result=result_data,
                artifacts=await self._get_artifacts(task, result_data),
                execution_time=execution_time,
                created_at=start_time
            )
            
            logger.info(f"Агент {self.name} завершил задачу {task.task_id}")
            return result
            
        except Exception as e:
            logger.error(f"Ошибка в агенте {self.name}: {str(e)}")
            execution_time = (datetime.now() - start_time).total_seconds()
            return AgentResult(
                task_id=task.task_id,
                agent_type=self.agent_type,
                status=TaskStatusEnum.FAILED,
                result={"error": str(e)},
                artifacts=[],
                execution_time=execution_time,
                created_at=start_time
            )
        finally:
            self.is_busy = False
            self.current_task = None
    
    @abstractmethod
    async def _execute_core_logic(self, task: AgentTask) -> Dict[str, Any]:
        """
        Основная логика выполнения задачи (должна быть реализована в наследниках)
        """
        pass
    
    async def _get_artifacts(self, task: AgentTask, result_data: Dict[str, Any]) -> List[str]:
        """
        Получение списка артефактов (файлов), созданных агентом
        """
        return []
    
    async def _call_openai(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """
        Вызов OpenAI API
        """
        try:
            response = await self.openai_client.chat.completions.create(
                model=kwargs.get('model', self.model),
                messages=messages,
                max_tokens=kwargs.get('max_tokens', self.max_tokens),
                temperature=kwargs.get('temperature', self.temperature)
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Ошибка вызова OpenAI API: {str(e)}")
            raise
    
    async def _create_system_prompt(self, task: AgentTask) -> str:
        """
        Создание системного промпта для агента
        """
        return f"""
        Ты {self.name} - {self.description}.
        
        Твои возможности: {', '.join(self.capabilities)}
        Доступные инструменты: {', '.join(self.tools)}
        
        Задача: {task.instruction}
        
        Контекст: {task.context}
        
        Отвечай на русском языке. Предоставь детальный и структурированный ответ.
        """
    
    async def _format_context(self, context: Dict[str, Any]) -> str:
        """
        Форматирование контекста для передачи в промпт
        """
        if not context:
            return "Контекст отсутствует"
        
        formatted = []
        for key, value in context.items():
            if isinstance(value, dict):
                formatted.append(f"{key}: {self._dict_to_string(value)}")
            elif isinstance(value, list):
                formatted.append(f"{key}: {', '.join(map(str, value))}")
            else:
                formatted.append(f"{key}: {value}")
        
        return "\n".join(formatted)
    
    def _dict_to_string(self, data: Dict[str, Any], indent: int = 0) -> str:
        """
        Преобразование словаря в строку для промпта
        """
        result = []
        for key, value in data.items():
            prefix = "  " * indent
            if isinstance(value, dict):
                result.append(f"{prefix}{key}:")
                result.append(self._dict_to_string(value, indent + 1))
            elif isinstance(value, list):
                result.append(f"{prefix}{key}: {', '.join(map(str, value))}")
            else:
                result.append(f"{prefix}{key}: {value}")
        return "\n".join(result)
    
    def get_status(self) -> Dict[str, Any]:
        """
        Получение текущего статуса агента
        """
        return {
            "agent_id": self.agent_id,
            "agent_type": self.agent_type.value,
            "name": self.name,
            "is_busy": self.is_busy,
            "current_task": self.current_task.task_id if self.current_task else None,
            "capabilities": self.capabilities,
            "tools": self.tools
        }
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Проверка здоровья агента
        """
        return {
            "agent_id": self.agent_id,
            "status": "healthy",
            "is_busy": self.is_busy,
            "uptime": datetime.now().isoformat()
        }