# Архитектура системы оркестрации агентов

## Общий обзор

Система представляет собой мультиагентную платформу для автоматизации создания и развития бизнеса. В основе лежит паттерн оркестрации, где центральный координатор управляет специализированными агентами.

## Компоненты системы

### 1. Оркестратор (Orchestrator)

**Файл:** `orchestrator/orchestrator.py`

Главный координатор системы, отвечающий за:
- Разбиение высокоуровневых миссий на задачи
- Распределение задач между агентами
- Управление зависимостями и последовательностью выполнения
- Координация параллельного выполнения
- Агрегация результатов

**Ключевые методы:**
- `execute_mission()` - главная точка входа для выполнения миссии
- `_execute_research_stage()` - этап исследования
- `_execute_business_planning_stage()` - этап бизнес-планирования
- `_execute_strategy_stage()` - параллельная разработка стратегий
- `_execute_implementation_stage()` - план реализации

### 2. Специализированные агенты

Каждый агент наследуется от `BaseAgent` и имеет свою специализацию:

#### Research Agent
- **Роль:** Исследование рынка
- **Функции:** Анализ рынка, конкурентная разведка, SWOT-анализ
- **LLM:** GPT-4 Turbo

#### Business Plan Agent
- **Роль:** Бизнес-планирование
- **Функции:** Создание бизнес-планов, финансовое моделирование
- **LLM:** Claude 3.5 Sonnet (лучше для структурированного планирования)

#### Marketing Agent
- **Роль:** Маркетинговая стратегия
- **Функции:** Стратегия продвижения, контент-план, воронки
- **LLM:** GPT-4 Turbo

#### Developer Agent
- **Роль:** Техническая разработка
- **Функции:** Архитектура, спецификации, выбор стека технологий
- **LLM:** Claude 3.5 Sonnet (лучше для технических задач)

#### Analytics Agent
- **Роль:** Аналитика и метрики
- **Функции:** KPI, дашборды, метрики эффективности
- **LLM:** GPT-4 Turbo

### 3. База знаний (Knowledge Base)

**Файл:** `knowledge_base/kb_manager.py`

Векторная база данных для хранения и поиска информации:

**Технологии:**
- PostgreSQL с расширением pgvector
- Sentence Transformers для эмбеддингов
- Косинусное сходство для поиска

**Функции:**
- Хранение результатов работы агентов
- Семантический поиск релевантной информации
- Динамическое обновление знаний
- Фильтрация по метаданным (тип агента, временные метки)

**Структура документа:**
```python
{
    "id": int,
    "content": str,  # Текстовое содержимое
    "embedding": vector(768),  # Векторное представление
    "metadata": {
        "agent_type": str,
        "task_id": str,
        "timestamp": str,
        "source": str
    }
}
```

### 4. API Server

**Файл:** `api/server.py`

FastAPI сервер для взаимодействия с системой:

**Endpoints:**
- `POST /mission/create` - Создание новой миссии
- `GET /mission/status` - Статус текущей миссии
- `GET /mission/history` - История выполненных миссий
- `GET /knowledge/stats` - Статистика базы знаний
- `GET /agents` - Список доступных агентов
- `GET /health` - Health check

## Поток выполнения миссии

```
1. Пользователь → API / CLI
   ↓
2. Оркестратор получает миссию
   ↓
3. STAGE 1: Исследование (параллельно)
   ├── Research Agent: Анализ рынка
   └── Research Agent: Анализ конкурентов
   ↓
4. STAGE 2: Бизнес-планирование
   └── Business Plan Agent: Создание бизнес-плана
       (использует результаты исследования)
   ↓
5. STAGE 3: Стратегии (параллельно)
   ├── Marketing Agent: Маркетинговая стратегия
   ├── Analytics Agent: Фреймворк аналитики
   └── Developer Agent: Техническая архитектура
   ↓
6. STAGE 4: Интеграция и план реализации
   └── Business Plan Agent: Интегрированный план
       (использует все предыдущие результаты)
   ↓
7. Результаты → База знаний
   ↓
8. Ответ пользователю
```

## Параллельное выполнение

Система использует `asyncio.gather()` для параллельного выполнения независимых задач:

```python
# Пример параллельного выполнения
tasks = [
    marketing_agent.execute_task(...),
    analytics_agent.execute_task(...),
    developer_agent.execute_task(...)
]
results = await asyncio.gather(*tasks)
```

**Преимущества:**
- Сокращение времени выполнения в 3-4 раза
- Эффективное использование ресурсов LLM API
- Независимые агенты не блокируют друг друга

## Межагентная коммуникация

Агенты могут обмениваться информацией двумя способами:

### 1. Через зависимости (Dependencies)
```python
task = {
    "task_id": "marketing_strategy",
    "description": "Create marketing strategy",
    "dependencies": {
        "market_research": research_result,
        "business_plan": business_plan_result
    }
}
```

### 2. Прямая коммуникация
```python
response = await agent1.communicate(agent2, {
    "type": "data_share",
    "subject": "insights",
    "data": {...}
})
```

## База знаний: Векторный поиск

### Процесс добавления документа:

1. Агент выполняет задачу
2. Генерируется эмбеддинг контента (768-мерный вектор)
3. Сохраняется в PostgreSQL с метаданными
4. Создается индекс для быстрого поиска

### Процесс поиска:

1. Запрос преобразуется в эмбеддинг
2. Вычисляется косинусное сходство с документами в БД
3. Возвращаются top-K наиболее релевантных документов
4. Агент использует найденный контекст для работы

### SQL запрос поиска:
```sql
SELECT content, metadata, 
       1 - (embedding <=> $1) as similarity
FROM knowledge_base
WHERE metadata->>'agent_type' = 'market_research'
ORDER BY embedding <=> $1 
LIMIT 10;
```

## Масштабирование

### Горизонтальное масштабирование:

1. **Celery Workers** (в docker-compose.yml):
   - Агенты могут быть вынесены в отдельные worker-процессы
   - Redis используется как брокер сообщений
   - Flower для мониторинга очередей

2. **Репликация БД:**
   - Master-Replica для PostgreSQL
   - Read replicas для поиска в базе знаний

3. **API Load Balancing:**
   - Несколько инстансов FastAPI за nginx/traefik

### Вертикальное масштабирование:

- Увеличение `max_parallel_agents` в настройках
- Больше worker-процессов Celery
- Больший connection pool для PostgreSQL

## Обработка ошибок

Каждый агент оборачивает выполнение задачи в try-except:

```python
try:
    result = await self._process_task(task, context)
    return {"status": "success", "result": result}
except Exception as e:
    logger.error(f"Task failed: {e}")
    return {"status": "error", "error": str(e)}
```

Оркестратор продолжает выполнение даже при ошибке одного агента, собирая частичные результаты.

## Конфигурация

Все настройки в `config/settings.py`:

```python
- openai_api_key: API ключ OpenAI
- anthropic_api_key: API ключ Anthropic
- database_url: PostgreSQL connection string
- redis_url: Redis connection string
- max_parallel_agents: Макс. параллельных агентов
- embedding_model: Модель для эмбеддингов
- vector_dimension: Размерность векторов (768)
```

## Мониторинг и логирование

- **Loguru** для структурированного логирования
- **Rich** для красивого вывода в консоль
- **Flower** для мониторинга Celery (http://localhost:5555)
- Логи сохраняются в `logs/orchestrator.log`

## Безопасность

1. API ключи хранятся в `.env` файле
2. PostgreSQL требует аутентификацию
3. FastAPI CORS настроен (можно ограничить домены)
4. Rate limiting можно добавить через middleware
5. Валидация входных данных через Pydantic

## Расширение системы

### Добавление нового агента:

1. Создать класс, наследующий `BaseAgent`
2. Реализовать `get_system_prompt()`
3. Добавить специфичные методы агента
4. Зарегистрировать в оркестраторе

```python
class NewAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            agent_id="new_001",
            name="New Specialist",
            role="new_role"
        )
    
    def get_system_prompt(self) -> str:
        return "You are an expert in..."
```

### Добавление нового workflow:

Создать новый метод в `AgentOrchestrator`:

```python
async def execute_custom_workflow(self, params):
    # Определить этапы
    # Координировать агентов
    # Вернуть результаты
    pass
```

## Производительность

### Типичное время выполнения:

- **Простая миссия:** 2-3 минуты
- **Средняя миссия:** 3-5 минут
- **Сложная миссия:** 5-8 минут

### Узкие места:

1. **API Rate Limits:** OpenAI/Anthropic имеют лимиты
   - Решение: добавить rate limiting и очереди
   
2. **Векторный поиск:** При большой БЗ
   - Решение: индексы IVFFlat, периодическая очистка

3. **LLM Response Time:** Зависит от провайдера
   - Решение: кэширование, streaming responses

## Стоимость выполнения

### Пример миссии (GPT-4 Turbo + Claude):

- **Tokens per agent:** ~3000-5000 (input + output)
- **Total tokens:** ~20,000-30,000
- **Cost (GPT-4 Turbo):** $0.20-0.30 per mission
- **Cost (Claude):** $0.15-0.25 per mission
- **Total:** ~$0.35-0.55 per mission

### Оптимизация стоимости:

1. Использовать GPT-3.5 для простых задач
2. Кэшировать результаты в БЗ
3. Batch processing для множества миссий
4. Self-hosted модели для части задач (Llama, Mistral)
