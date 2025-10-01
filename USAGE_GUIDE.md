# Руководство по использованию

## Быстрый старт

### 1. Установка и настройка

```bash
# Клонировать репозиторий
git clone <repository>
cd agent-orchestrator

# Создать виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate  # Windows

# Установить зависимости
pip install -r requirements.txt

# Настроить переменные окружения
cp .env.example .env
# Отредактировать .env и добавить API ключи
```

### 2. Запуск инфраструктуры

```bash
# Запустить PostgreSQL и Redis через Docker
docker-compose up -d

# Проверить статус
docker-compose ps

# Инициализировать базу данных
python scripts/init_db.py
```

### 3. Первый запуск

```bash
# Запустить главный скрипт с примером
python main.py

# Или запустить API сервер
uvicorn api.server:app --reload --host 0.0.0.0 --port 8000
```

## Использование через CLI

### Пример 1: Онлайн-школа программирования

```python
from orchestrator import AgentOrchestrator
import asyncio

async def main():
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    mission = {
        "goal": "Создать онлайн-школу по программированию",
        "description": "Платформа с видео-курсами и практикой",
        "target_audience": "Начинающие разработчики 18-35 лет",
        "budget": 50000,
        "timeline": "3 месяца"
    }
    
    result = await orchestrator.execute_mission(mission)
    print(f"Mission completed: {result['mission_id']}")
    
    await orchestrator.close()

asyncio.run(main())
```

### Пример 2: E-commerce бизнес

```python
mission = {
    "goal": "Запустить интернет-магазин экологичных товаров",
    "target_audience": "Экологически осознанные покупатели 25-45 лет",
    "budget": 100000,
    "timeline": "4 месяца",
    "requirements": {
        "categories": ["уборка", "личный уход", "товары для дома"],
        "features": ["магазин", "подписка", "блог"]
    }
}
```

### Пример 3: SaaS продукт

```python
mission = {
    "goal": "Создать SaaS-платформу для управления соцсетями",
    "target_audience": "SMM-специалисты, маркетологи",
    "budget": 75000,
    "timeline": "6 месяцев",
    "requirements": {
        "platforms": ["Instagram", "Facebook", "LinkedIn"],
        "features": ["календарь контента", "аналитика", "авто-постинг"]
    }
}
```

## Использование через API

### Запуск API сервера

```bash
uvicorn api.server:app --reload
```

API будет доступен на: http://localhost:8000
Документация: http://localhost:8000/docs

### Создание миссии через API

```python
import requests

url = "http://localhost:8000/mission/create"

mission = {
    "goal": "Создать мобильное приложение для доставки еды",
    "target_audience": "Горожане 20-40 лет",
    "budget": 80000,
    "timeline": "5 месяцев"
}

response = requests.post(url, json=mission)
result = response.json()

print(f"Mission ID: {result['mission_id']}")
print(f"Status: {result['status']}")
```

### Проверка статуса

```python
import requests

response = requests.get("http://localhost:8000/mission/status")
status = response.json()

print(f"Orchestrator status: {status['orchestrator_status']}")
print(f"Active agents: {len(status['agents'])}")
```

### Получение истории

```python
response = requests.get("http://localhost:8000/mission/history")
history = response.json()

for mission in history['missions']:
    print(f"{mission['mission_id']}: {mission['goal']}")
```

### Статистика базы знаний

```python
response = requests.get("http://localhost:8000/knowledge/stats")
stats = response.json()

print(f"Total documents: {stats['total_documents']}")
print(f"By agent type: {stats['by_agent_type']}")
```

## Работа с отдельными агентами

### Research Agent

```python
from agents import ResearchAgent

agent = ResearchAgent()

# Анализ рынка
result = await agent.analyze_market(
    industry="онлайн-образование",
    region="Россия"
)

# Конкурентный анализ
result = await agent.competitive_analysis(
    competitors=["Skillbox", "Нетология", "Geekbrains"],
    industry="онлайн-образование"
)
```

### Business Plan Agent

```python
from agents import BusinessPlanAgent

agent = BusinessPlanAgent()

# Создание бизнес-плана
result = await agent.create_business_plan(
    business_idea="Онлайн-школа дизайна",
    market_research=research_data
)

# Финансовая модель
result = await agent.create_financial_model(
    business_type="subscription_saas",
    revenue_streams=["subscriptions", "courses", "consulting"],
    initial_investment=50000
)
```

### Marketing Agent

```python
from agents import MarketingAgent

agent = MarketingAgent()

# Маркетинговая стратегия
result = await agent.create_marketing_strategy(
    business_type="saas",
    target_audience={
        "age": "25-45",
        "occupation": "маркетологи",
        "pain_points": ["нехватка времени", "много инструментов"]
    },
    budget=30000
)

# План соцсетей
result = await agent.create_social_media_plan(
    platforms=["Instagram", "LinkedIn", "Telegram"],
    business_type="b2b_saas",
    posting_frequency="daily"
)
```

### Developer Agent

```python
from agents import DeveloperAgent

agent = DeveloperAgent()

# Спецификация лендинга
result = await agent.create_landing_page_spec(
    business_info={
        "name": "EcoClean",
        "description": "Экологичная уборка дома"
    }
)

# Спецификация MVP
result = await agent.create_mvp_specification(
    product_idea="Платформа для удаленной команды",
    features=["task management", "video calls", "file sharing"],
    target_users="Удаленные команды 5-50 человек"
)
```

### Analytics Agent

```python
from agents import AnalyticsAgent

agent = AnalyticsAgent()

# Аналитический фреймворк
result = await agent.create_analytics_framework(
    business_type="saas",
    goals=["growth", "retention", "revenue"]
)

# Анализ производительности
result = await agent.analyze_performance(
    metrics={
        "mrr": 50000,
        "churn": 5,
        "cac": 150,
        "ltv": 1200
    },
    time_period="Q1 2024"
)
```

## Работа с базой знаний

### Прямой доступ к базе знаний

```python
from knowledge_base import KnowledgeBaseManager

kb = KnowledgeBaseManager()
await kb.initialize()

# Добавить документ
doc_id = await kb.add_document(
    content="Анализ рынка онлайн-образования показал...",
    metadata={
        "type": "market_research",
        "industry": "education",
        "date": "2024-01"
    }
)

# Поиск
results = await kb.search(
    query="тренды онлайн-образования",
    top_k=5,
    filter_metadata={"type": "market_research"}
)

for result in results:
    print(f"Similarity: {result['similarity']:.3f}")
    print(f"Content: {result['content'][:200]}...")

# Статистика
stats = await kb.get_statistics()
print(f"Total docs: {stats['total_documents']}")
```

## Кастомизация агентов

### Создание своего агента

```python
from agents.base_agent import BaseAgent
from typing import Dict, Any

class CustomAgent(BaseAgent):
    """Кастомный агент для специфичной задачи."""
    
    def __init__(self):
        super().__init__(
            agent_id="custom_001",
            name="Custom Specialist",
            role="custom_role",
            use_anthropic=True  # или False для GPT
        )
    
    def get_system_prompt(self) -> str:
        return """
        You are an expert in [YOUR DOMAIN].
        
        Your responsibilities:
        1. [Task 1]
        2. [Task 2]
        
        Always provide:
        - [Output 1]
        - [Output 2]
        """
    
    async def custom_method(self, params: Dict[str, Any]):
        """Специфичный метод агента."""
        task = {
            "task_id": f"custom_task_{params['id']}",
            "description": params['description'],
            "requirements": params['requirements']
        }
        
        return await self.execute_task(task)
```

### Использование кастомного агента

```python
# В оркестраторе
from agents.custom_agent import CustomAgent

class CustomOrchestrator(AgentOrchestrator):
    def __init__(self):
        super().__init__()
        self.custom_agent = CustomAgent()
        self.agents["custom"] = self.custom_agent
    
    async def execute_custom_workflow(self, mission):
        # Ваша логика координации
        result = await self.custom_agent.custom_method({
            "id": "test",
            "description": "Do something",
            "requirements": "..."
        })
        return result
```

## Продвинутые сценарии

### Параллельное выполнение множества миссий

```python
import asyncio

async def run_multiple_missions(missions):
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    tasks = [
        orchestrator.execute_mission(mission)
        for mission in missions
    ]
    
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    await orchestrator.close()
    return results

# Использование
missions = [mission1, mission2, mission3]
results = asyncio.run(run_multiple_missions(missions))
```

### Инкрементальное выполнение

```python
# Выполнить только исследование
research_results = await orchestrator._execute_research_stage(mission)

# Проверить результаты, затем продолжить
if validate(research_results):
    business_plan = await orchestrator._execute_business_planning_stage(
        mission, research_results
    )
```

### Сохранение и восстановление состояния

```python
import json

# Сохранить результат
with open(f"results/{mission_id}.json", "w") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

# Загрузить и использовать
with open(f"results/{mission_id}.json", "r") as f:
    previous_result = json.load(f)
    
# Продолжить с предыдущих результатов
new_mission = {
    "goal": "Расширить предыдущий бизнес",
    "previous_mission": previous_result
}
```

## Мониторинг и отладка

### Логирование

```python
from loguru import logger

# Настроить уровень логирования
logger.remove()
logger.add(
    "logs/debug.log",
    level="DEBUG",
    rotation="1 MB"
)

# В коде
logger.debug("Подробная информация")
logger.info("Информационное сообщение")
logger.warning("Предупреждение")
logger.error("Ошибка")
```

### Flower для мониторинга Celery

```bash
# Запустить Flower
celery -A orchestrator.tasks flower --port=5555

# Открыть в браузере
http://localhost:5555
```

### Проверка здоровья системы

```bash
# Health check
curl http://localhost:8000/health

# Статус агентов
curl http://localhost:8000/mission/status

# Статистика БЗ
curl http://localhost:8000/knowledge/stats
```

## Оптимизация производительности

### 1. Кэширование

```python
from functools import lru_cache

@lru_cache(maxsize=100)
async def cached_search(query: str):
    return await kb.search(query)
```

### 2. Batch processing

```python
# Обработать несколько задач одним вызовом LLM
combined_task = {
    "subtasks": [task1, task2, task3]
}
```

### 3. Уменьшение размера промптов

```python
# Использовать только top-3 релевантных документов
results = await kb.search(query, top_k=3)
```

## Troubleshooting

### Проблема: "Failed to connect to database"
```bash
# Проверить, запущен ли PostgreSQL
docker-compose ps

# Перезапустить
docker-compose restart postgres

# Проверить логи
docker-compose logs postgres
```

### Проблема: "Rate limit exceeded"
```python
# Добавить задержки между запросами
import asyncio
await asyncio.sleep(1)

# Или использовать rate limiter
from aiohttp import ClientSession
# Настроить rate limiting
```

### Проблема: "Out of memory"
```python
# Уменьшить max_parallel_agents
settings.max_parallel_agents = 2

# Очистить старые записи в БЗ
await kb.delete_old_documents(days=30)
```

## Best Practices

1. **Всегда закрывайте соединения**
   ```python
   try:
       await orchestrator.initialize()
       # работа
   finally:
       await orchestrator.close()
   ```

2. **Используйте конкретные запросы**
   - Плохо: "Создай бизнес"
   - Хорошо: "Создай онлайн-школу Python для начинающих, бюджет $50k"

3. **Проверяйте результаты**
   ```python
   if result['status'] == 'success':
       # обработка успеха
   else:
       # обработка ошибки
   ```

4. **Логируйте важные события**
   ```python
   logger.info(f"Starting mission: {mission['goal']}")
   ```

5. **Регулярно очищайте базу знаний**
   ```python
   # Раз в месяц удалять старые данные
   ```
