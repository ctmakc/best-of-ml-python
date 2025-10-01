# ⚡ Быстрый старт - 5 минут

## Шаг 1: Клонирование и установка (2 минуты)

```bash
# Клонировать репозиторий
git clone <repository-url>
cd agent-orchestrator

# Создать виртуальное окружение
python -m venv venv

# Активировать (Linux/Mac)
source venv/bin/activate

# Или для Windows
# venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt
```

## Шаг 2: Настройка API ключей (1 минута)

```bash
# Скопировать пример конфига
cp .env.example .env

# Открыть .env в редакторе
nano .env  # или vim, или любой редактор

# Добавить ваши API ключи:
# OPENAI_API_KEY=sk-...
# ANTHROPIC_API_KEY=sk-ant-...
```

### Где получить ключи?

- **OpenAI:** https://platform.openai.com/api-keys
- **Anthropic:** https://console.anthropic.com/settings/keys

## Шаг 3: Запуск инфраструктуры (1 минута)

```bash
# Запустить PostgreSQL и Redis через Docker
docker-compose up -d

# Проверить, что контейнеры запущены
docker-compose ps

# Должны увидеть:
# agent_postgres    running
# agent_redis       running
```

**Нет Docker?** Установите:
- Linux: `sudo apt-get install docker.io docker-compose`
- Mac: Docker Desktop - https://www.docker.com/products/docker-desktop
- Windows: Docker Desktop

## Шаг 4: Инициализация базы данных (30 секунд)

```bash
# Создать таблицы и индексы
python scripts/init_db.py

# Должны увидеть:
# ✓ pgvector extension enabled
# ✓ knowledge_base table created
# ✓ Vector similarity index created
# ✓ Database initialization complete!
```

## Шаг 5: Первый запуск! (30 секунд)

### Вариант A: CLI демонстрация

```bash
python main.py
```

Система запустит пример миссии: "Создать онлайн-школу программирования"

Вы увидите:
```
🚀 Multi-Agent Business Orchestration System
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ Система готова!

Доступные агенты
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Research Specialist | Исследования | Анализ рынка...
Business Planner    | Бизнес-план  | Финансовая модель...
...

→ Запуск миссии...

============================================================
STAGE 1: Market Research
============================================================
Research Specialist starting task: Analyze the онлайн-образование market
...
```

### Вариант B: API сервер

```bash
# В одном терминале
uvicorn api.server:app --reload

# В другом терминале
curl -X POST http://localhost:8000/mission/create \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "Создать онлайн-школу программирования",
    "target_audience": "Начинающие разработчики",
    "budget": 50000,
    "timeline": "3 месяца"
  }'
```

**Или откройте в браузере:**
- API Docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

---

## 🎉 Готово!

Система работает! Теперь можно:

### Попробовать свою миссию

Создайте файл `my_mission.py`:

```python
import asyncio
from orchestrator import AgentOrchestrator

async def main():
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    mission = {
        "goal": "ВАШ БИЗНЕС-ИДЕЯ",
        "target_audience": "ВАША АУДИТОРИЯ",
        "budget": 50000,
        "timeline": "3 месяца"
    }
    
    result = await orchestrator.execute_mission(mission)
    
    print(f"\n✓ Mission ID: {result['mission_id']}")
    print(f"✓ Status: {result['status']}")
    print(f"✓ Time: {result['execution_time']:.2f}s")
    
    await orchestrator.close()

asyncio.run(main())
```

Запустить:
```bash
python my_mission.py
```

---

## 🔍 Что дальше?

1. **Изучить примеры:**
   ```bash
   python examples/example_usage.py
   ```

2. **Почитать документацию:**
   - [USAGE_GUIDE.md](USAGE_GUIDE.md) - полное руководство
   - [ARCHITECTURE.md](ARCHITECTURE.md) - архитектура

3. **Работать с отдельными агентами:**
   ```python
   from agents import ResearchAgent
   
   agent = ResearchAgent()
   result = await agent.analyze_market(
       industry="ваша индустрия",
       region="Россия"
   )
   ```

4. **Использовать API:**
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

5. **Проверить базу знаний:**
   ```bash
   curl http://localhost:8000/knowledge/stats
   ```

---

## ❓ Проблемы?

### Ошибка: "Failed to connect to database"

```bash
# Проверить Docker контейнеры
docker-compose ps

# Перезапустить
docker-compose restart

# Или пересоздать
docker-compose down
docker-compose up -d
```

### Ошибка: "Invalid API key"

```bash
# Проверить .env файл
cat .env | grep API_KEY

# Убедиться что ключи корректные
# Проверить на https://platform.openai.com/api-keys
```

### Ошибка: "Module not found"

```bash
# Переустановить зависимости
pip install -r requirements.txt --force-reinstall

# Проверить активацию venv
which python  # должен показать путь в venv
```

### Ошибка: "Port already in use"

```bash
# Использовать другой порт
uvicorn api.server:app --port 8001

# Или найти и убить процесс
lsof -i :8000
kill -9 <PID>
```

---

## 🎯 Минимальные требования

- **Python:** 3.11 или выше
- **Docker:** 20.10 или выше
- **RAM:** 4 GB минимум, 8 GB рекомендуется
- **Диск:** 2 GB свободного места
- **Интернет:** для API вызовов к OpenAI/Anthropic

---

## 💡 Полезные команды

```bash
# Проверить логи
tail -f logs/orchestrator.log

# Проверить Docker логи
docker-compose logs -f postgres
docker-compose logs -f redis

# Остановить всё
docker-compose down

# Очистить данные и начать заново
docker-compose down -v
docker-compose up -d
python scripts/init_db.py

# Запустить тесты
pytest tests/ -v

# Проверить статус API
curl http://localhost:8000/health

# Flower (мониторинг задач)
docker-compose up flower
# Откройте http://localhost:5555
```

---

## 📚 Следующие шаги

После успешного запуска:

1. ✅ **Запустить демо** - `python main.py`
2. ✅ **Попробовать API** - http://localhost:8000/docs
3. 📖 **Прочитать USAGE_GUIDE.md** - детальные примеры
4. 🏗️ **Изучить ARCHITECTURE.md** - как всё работает
5. 🛠️ **Создать своего агента** - расширить систему
6. 🚀 **Деплоить в production** - Docker + cloud

---

## 🎊 Готово к использованию!

Система запущена и готова создавать бизнес-планы!

**Время настройки:** 5 минут  
**Время первой миссии:** 3-5 минут  
**Стоимость миссии:** ~$0.50  

Enjoy! 🚀
