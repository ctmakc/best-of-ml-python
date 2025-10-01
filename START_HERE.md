# 👋 Начните отсюда!

## Добро пожаловать в Multi-Agent Business Orchestration System

Это система, которая использует AI-агентов для автоматизации создания бизнеса от идеи до плана запуска.

---

## 🎯 Что это такое?

Вы говорите системе: **"Создай онлайн-школу программирования"**

Система за 5 минут создаст:
- ✅ Исследование рынка и конкурентов
- ✅ Бизнес-план с финансовыми прогнозами
- ✅ Маркетинговую стратегию
- ✅ Техническую архитектуру
- ✅ Аналитический фреймворк
- ✅ План реализации по неделям

**Стоимость:** ~$0.50  
**Время:** 3-5 минут  
**Вместо:** $10,000+ и 2-4 недели работы консультантов

---

## 🚀 Быстрый старт (выберите путь)

### Вариант A: Хочу сразу попробовать! (5 минут)

```bash
# 1. Установка
git clone <repo>
cd agent-orchestrator
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 2. Настройка API ключей
cp .env.example .env
nano .env  # добавьте OPENAI_API_KEY и ANTHROPIC_API_KEY

# 3. Инфраструктура
docker-compose up -d

# 4. Инициализация БД
python scripts/init_db.py

# 5. Запуск!
python main.py
```

📖 **Детали:** [QUICKSTART.md](QUICKSTART.md)

---

### Вариант B: Хочу сначала изучить (15 минут)

1. **Прочитайте обзор:**
   - [README.md](README.md) - что умеет система

2. **Посмотрите примеры:**
   - [examples/example_usage.py](examples/example_usage.py)

3. **Изучите архитектуру:**
   - [DIAGRAMS.md](DIAGRAMS.md) - визуальные схемы
   - [ARCHITECTURE.md](ARCHITECTURE.md) - детали

4. **Попробуйте:**
   - [QUICKSTART.md](QUICKSTART.md) - запуск

---

### Вариант C: Разработчик, хочу разбираться (30 минут)

1. **Архитектура:**
   - [ARCHITECTURE.md](ARCHITECTURE.md) - полная архитектура
   - [PROJECT_FILES.md](PROJECT_FILES.md) - структура файлов

2. **Код:**
   - `agents/base_agent.py` - базовый класс
   - `orchestrator/orchestrator.py` - координатор
   - `knowledge_base/kb_manager.py` - векторная БД

3. **API:**
   - `api/server.py` - FastAPI endpoints
   - После запуска: http://localhost:8000/docs

4. **Кастомизация:**
   - [USAGE_GUIDE.md](USAGE_GUIDE.md) - примеры расширения

---

## 📚 Полная карта документации

```
START_HERE.md (вы здесь) ← Начните отсюда
    │
    ├─→ QUICKSTART.md         Быстрый старт за 5 минут
    │
    ├─→ README.md              Обзор проекта и возможностей
    │
    ├─→ USAGE_GUIDE.md         Детальные примеры использования
    │       │
    │       ├─ CLI примеры
    │       ├─ API примеры
    │       ├─ Работа с агентами
    │       └─ Кастомизация
    │
    ├─→ ARCHITECTURE.md        Архитектура системы
    │       │
    │       ├─ Компоненты
    │       ├─ Поток данных
    │       ├─ База знаний
    │       └─ Масштабирование
    │
    ├─→ DIAGRAMS.md            Визуальные диаграммы
    │       │
    │       ├─ Архитектура
    │       ├─ Workflow
    │       ├─ Взаимодействие агентов
    │       └─ Масштабирование
    │
    ├─→ SUMMARY.md             Резюме и метрики
    │       │
    │       ├─ Ключевые фичи
    │       ├─ Технологии
    │       └─ Статистика
    │
    └─→ PROJECT_FILES.md       Список всех файлов
            │
            ├─ Структура
            ├─ Описание файлов
            └─ Зависимости
```

---

## 💡 Частые вопросы

### Q: Нужны ли API ключи?
**A:** Да, OpenAI и Anthropic. Получить можно за 5 минут:
- OpenAI: https://platform.openai.com/api-keys
- Anthropic: https://console.anthropic.com/settings/keys

### Q: Сколько это стоит?
**A:** ~$0.35-0.55 за одну миссию (создание бизнес-плана)

### Q: Как долго выполняется?
**A:** 3-5 минут на полную миссию

### Q: Можно запустить без Docker?
**A:** Можно, но нужно самостоятельно установить PostgreSQL и Redis

### Q: Можно использовать только часть агентов?
**A:** Да! Можно работать с агентами напрямую. См. [USAGE_GUIDE.md](USAGE_GUIDE.md)

### Q: Можно добавить своих агентов?
**A:** Да! Примеры в [USAGE_GUIDE.md](USAGE_GUIDE.md) → Кастомизация агентов

### Q: Где хранятся результаты?
**A:** В векторной базе данных (PostgreSQL + pgvector)

### Q: Можно использовать другие LLM?
**A:** Да, система поддерживает любые LLM через LangChain

---

## 🎓 Сценарии использования

### Для предпринимателя:
```
1. Прочитайте README.md
2. Запустите python main.py
3. Измените mission в main.py под свою идею
4. Получите бизнес-план!
```

### Для разработчика:
```
1. Изучите ARCHITECTURE.md
2. Прочитайте код в agents/ и orchestrator/
3. Запустите API: uvicorn api.server:app --reload
4. Интегрируйте в свой проект!
```

### Для исследователя:
```
1. Изучите DIAGRAMS.md
2. Прочитайте ARCHITECTURE.md
3. Запустите систему и изучите логи
4. Экспериментируйте с агентами!
```

---

## 🛠️ Следующие шаги

После прочтения этого файла:

### 1️⃣ Новичок в системе?
→ Перейдите к [QUICKSTART.md](QUICKSTART.md)

### 2️⃣ Хотите увидеть примеры?
→ Откройте [examples/example_usage.py](examples/example_usage.py)

### 3️⃣ Нужны детали?
→ Читайте [USAGE_GUIDE.md](USAGE_GUIDE.md)

### 4️⃣ Интересна архитектура?
→ Изучите [ARCHITECTURE.md](ARCHITECTURE.md) и [DIAGRAMS.md](DIAGRAMS.md)

### 5️⃣ Хотите вклад в проект?
→ См. [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 📞 Помощь

Если что-то не работает:

1. **Проверьте логи:**
   ```bash
   tail -f logs/orchestrator.log
   docker-compose logs
   ```

2. **Частые проблемы:**
   - "Failed to connect to database" → `docker-compose restart`
   - "Invalid API key" → Проверьте `.env` файл
   - "Module not found" → `pip install -r requirements.txt`

3. **Документация:**
   - [QUICKSTART.md](QUICKSTART.md) → Troubleshooting

4. **Сообщество:**
   - GitHub Issues
   - GitHub Discussions

---

## 🌟 Что дальше?

После успешного запуска:

- ✅ Попробуйте свою бизнес-идею
- ✅ Изучите API через Swagger UI
- ✅ Создайте своего агента
- ✅ Интегрируйте в свой проект
- ✅ Поделитесь опытом!

---

## 🎉 Приятного использования!

Система готова помочь вам создавать и развивать бизнес с помощью AI!

**Начните с:** [QUICKSTART.md](QUICKSTART.md) → 5 минут до первого результата!

---

*Создано с ❤️ используя GPT-4, Claude 3.5, LangChain, FastAPI*
