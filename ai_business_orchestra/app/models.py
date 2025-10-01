"""
Модели данных для AI Business Orchestra
"""

from pydantic import BaseModel, Field
from typing import Dict, List, Optional, Any, Union
from datetime import datetime
from enum import Enum

class BusinessType(str, Enum):
    """Типы бизнеса"""
    ECOMMERCE = "e-commerce"
    SAAS = "saas"
    MARKETPLACE = "marketplace"
    CONSULTING = "consulting"
    MANUFACTURING = "manufacturing"
    RESTAURANT = "restaurant"
    RETAIL = "retail"
    OTHER = "other"

class TaskStatusEnum(str, Enum):
    """Статусы задач"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

class AgentType(str, Enum):
    """Типы агентов"""
    RESEARCH = "research"
    BUSINESS_ANALYST = "business_analyst"
    MARKETING = "marketing"
    DEVELOPER = "developer"
    CONTENT = "content"
    CONDUCTOR = "conductor"

class BusinessRequest(BaseModel):
    """Запрос на создание бизнеса"""
    business_type: BusinessType = Field(..., description="Тип бизнеса")
    industry: str = Field(..., description="Отрасль")
    target_market: str = Field(..., description="Целевая аудитория")
    budget: Optional[float] = Field(None, description="Бюджет в рублях")
    timeline: str = Field(..., description="Временные рамки")
    location: Optional[str] = Field(None, description="Географическое расположение")
    additional_requirements: Optional[str] = Field(None, description="Дополнительные требования")
    
    class Config:
        schema_extra = {
            "example": {
                "business_type": "e-commerce",
                "industry": "детские товары",
                "target_market": "молодые родители 25-35 лет",
                "budget": 500000,
                "timeline": "3 месяца",
                "location": "Москва",
                "additional_requirements": "Экологичные товары, доставка по России"
            }
        }

class TaskStatus(BaseModel):
    """Статус задачи"""
    task_id: str
    status: TaskStatusEnum
    progress: float = Field(0.0, ge=0.0, le=100.0, description="Прогресс в процентах")
    current_stage: Optional[str] = None
    active_agents: List[str] = []
    completed_stages: List[str] = []
    estimated_completion: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    error_message: Optional[str] = None

class AgentTask(BaseModel):
    """Задача для агента"""
    task_id: str
    agent_type: AgentType
    instruction: str
    context: Dict[str, Any] = {}
    dependencies: List[str] = []
    priority: int = Field(1, ge=1, le=10)
    deadline: Optional[datetime] = None

class AgentResult(BaseModel):
    """Результат работы агента"""
    task_id: str
    agent_type: AgentType
    status: TaskStatusEnum
    result: Dict[str, Any] = {}
    artifacts: List[str] = []  # Пути к созданным файлам
    execution_time: float
    created_at: datetime

class BusinessPlan(BaseModel):
    """Бизнес-план"""
    executive_summary: str
    market_analysis: Dict[str, Any]
    business_model: Dict[str, Any]
    marketing_strategy: Dict[str, Any]
    financial_projections: Dict[str, Any]
    risk_analysis: Dict[str, Any]
    implementation_plan: Dict[str, Any]

class MarketResearch(BaseModel):
    """Результаты исследования рынка"""
    market_size: Dict[str, Any]
    competitors: List[Dict[str, Any]]
    target_audience: Dict[str, Any]
    trends: List[str]
    opportunities: List[str]
    threats: List[str]

class MarketingStrategy(BaseModel):
    """Маркетинговая стратегия"""
    positioning: str
    channels: List[Dict[str, Any]]
    content_plan: Dict[str, Any]
    budget_allocation: Dict[str, float]
    kpis: List[Dict[str, Any]]
    campaign_timeline: Dict[str, Any]

class TechnicalSpec(BaseModel):
    """Техническая спецификация"""
    architecture: Dict[str, Any]
    technology_stack: List[str]
    features: List[Dict[str, Any]]
    integrations: List[str]
    security_requirements: List[str]
    scalability_plan: Dict[str, Any]

class BusinessResult(BaseModel):
    """Итоговый результат создания бизнеса"""
    task_id: str
    business_request: BusinessRequest
    business_plan: Optional[BusinessPlan] = None
    market_research: Optional[MarketResearch] = None
    marketing_strategy: Optional[MarketingStrategy] = None
    technical_spec: Optional[TechnicalSpec] = None
    website_url: Optional[str] = None
    created_files: List[str] = []
    recommendations: List[str] = []
    next_steps: List[str] = []
    total_cost_estimate: Optional[float] = None
    roi_projection: Optional[Dict[str, Any]] = None
    created_at: datetime
    completed_at: Optional[datetime] = None

class KnowledgeEntry(BaseModel):
    """Запись в базе знаний"""
    id: str
    title: str
    content: str
    category: str
    tags: List[str] = []
    source: str
    confidence: float = Field(1.0, ge=0.0, le=1.0)
    created_at: datetime
    updated_at: datetime
    metadata: Dict[str, Any] = {}

class AgentConfig(BaseModel):
    """Конфигурация агента"""
    agent_id: str
    agent_type: AgentType
    name: str
    description: str
    capabilities: List[str]
    max_concurrent_tasks: int = 1
    timeout_seconds: int = 3600
    retry_attempts: int = 3
    model_config: Dict[str, Any] = {}
    tools: List[str] = []

class SystemMetrics(BaseModel):
    """Метрики системы"""
    active_tasks: int
    completed_tasks: int
    failed_tasks: int
    active_agents: int
    knowledge_base_size: int
    average_task_duration: float
    success_rate: float
    timestamp: datetime