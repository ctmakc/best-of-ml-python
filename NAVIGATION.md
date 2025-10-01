# 🗺️ Навигация по проекту

## 📍 Вы здесь: Multi-Agent Business Orchestration System

Быстрая навигация по всем файлам и ресурсам проекта.

---

## 🚀 Быстрый старт (выберите путь)

| Я хочу... | Перейти к → |
|-----------|-------------|
| 👀 **Узнать что это** | [START_HERE.md](START_HERE.md) |
| ⚡ **Запустить за 5 минут** | [QUICKSTART.md](QUICKSTART.md) |
| 📖 **Изучить возможности** | [README.md](README.md) |
| 🛠️ **Использовать детально** | [USAGE_GUIDE.md](USAGE_GUIDE.md) |
| 🏗️ **Понять архитектуру** | [ARCHITECTURE.md](ARCHITECTURE.md) |
| 📊 **Посмотреть диаграммы** | [DIAGRAMS.md](DIAGRAMS.md) |
| 📈 **Узнать метрики** | [SUMMARY.md](SUMMARY.md) или [FINAL_SUMMARY_RU.md](FINAL_SUMMARY_RU.md) |
| 📁 **Понять структуру** | [PROJECT_FILES.md](PROJECT_FILES.md) |
| 💻 **Посмотреть код** | См. раздел "Код" ниже |

---

## 📚 Документация по порядку

Рекомендуемый порядок чтения:

```
1. START_HERE.md        ← Начните здесь! Обзор и выбор пути
   ↓
2. QUICKSTART.md        ← Запуск за 5 минут
   ↓
3. README.md            ← Полный обзор возможностей
   ↓
4. USAGE_GUIDE.md       ← Детальные примеры
   ↓
5. ARCHITECTURE.md      ← Как всё работает
   ↓
6. DIAGRAMS.md          ← Визуализация
   ↓
7. SUMMARY.md           ← Ключевые метрики
```

---

## 💻 Код (что где искать)

### Агенты
```
agents/
├── base_agent.py           → Базовый класс, начните отсюда
├── research_agent.py       → Исследование рынка
├── business_plan_agent.py  → Бизнес-планирование
├── marketing_agent.py      → Маркетинг
├── developer_agent.py      → Разработка
└── analytics_agent.py      → Аналитика
```

### Оркестратор
```
orchestrator/
└── orchestrator.py         → Координация агентов, главная логика
```

### База знаний
```
knowledge_base/
└── kb_manager.py           → Векторная БД, поиск, хранение
```

### API
```
api/
└── server.py               → FastAPI endpoints, Swagger docs
```

### Конфигурация
```
config/
└── settings.py             → Все настройки системы
```

### Скрипты
```
scripts/
└── init_db.py              → Инициализация базы данных
```

### Примеры
```
examples/
└── example_usage.py        → Рабочие примеры использования
```

### Тесты
```
tests/
└── test_orchestrator.py    → Базовые тесты
```

---

## 🎯 Сценарии использования

### Хочу просто попробовать
```bash
1. QUICKSTART.md → следуйте инструкциям
2. python main.py → запустите пример
3. ✅ Готово!
```

### Хочу использовать в своем проекте
```bash
1. USAGE_GUIDE.md → изучите примеры
2. examples/example_usage.py → скопируйте шаблон
3. Адаптируйте под свою задачу
```

### Хочу понять как работает
```bash
1. ARCHITECTURE.md → изучите архитектуру
2. DIAGRAMS.md → посмотрите схемы
3. agents/base_agent.py → читайте код
4. orchestrator/orchestrator.py → понимайте логику
```

### Хочу расширить систему
```bash
1. USAGE_GUIDE.md → раздел "Кастомизация"
2. agents/base_agent.py → изучите базовый класс
3. Создайте своего агента
4. Добавьте в orchestrator
```

---

## 🔍 Что где искать

### Вопрос: Как работает параллельное выполнение?
→ `orchestrator/orchestrator.py` + [ARCHITECTURE.md](ARCHITECTURE.md)

### Вопрос: Как агенты общаются?
→ `agents/base_agent.py` (методы `communicate`, `receive_message`)

### Вопрос: Как работает база знаний?
→ `knowledge_base/kb_manager.py` + [ARCHITECTURE.md](ARCHITECTURE.md)

### Вопрос: Как добавить своего агента?
→ [USAGE_GUIDE.md](USAGE_GUIDE.md) раздел "Кастомизация агентов"

### Вопрос: Какие есть примеры?
→ `examples/example_usage.py`

### Вопрос: Как работает API?
→ `api/server.py` или http://localhost:8000/docs (после запуска)

### Вопрос: Как настроить систему?
→ `.env.example` + `config/settings.py`

### Вопрос: Какие зависимости нужны?
→ `requirements.txt`

### Вопрос: Как запустить в Docker?
→ `docker-compose.yml` + [QUICKSTART.md](QUICKSTART.md)

---

## 📊 Диаграммы и визуализация

Все в [DIAGRAMS.md](DIAGRAMS.md):
- Общая архитектура
- Поток выполнения миссии
- Взаимодействие агентов
- Векторный поиск
- API flow
- Масштабирование

---

## 🎓 Учебные материалы

### Для начинающих:
1. [START_HERE.md](START_HERE.md) - обзор
2. [QUICKSTART.md](QUICKSTART.md) - практика
3. `examples/example_usage.py` - код

### Для продвинутых:
1. [ARCHITECTURE.md](ARCHITECTURE.md) - теория
2. `agents/base_agent.py` - паттерны
3. `orchestrator/orchestrator.py` - оркестрация
4. [USAGE_GUIDE.md](USAGE_GUIDE.md) - продвинутые примеры

### Для архитекторов:
1. [DIAGRAMS.md](DIAGRAMS.md) - визуализация
2. [ARCHITECTURE.md](ARCHITECTURE.md) - детали
3. [SUMMARY.md](SUMMARY.md) - метрики и производительность

---

## 🔧 Настройка и запуск

| Задача | Файл/Команда |
|--------|--------------|
| Установить зависимости | `pip install -r requirements.txt` |
| Настроить конфиг | `.env.example` → `.env` |
| Запустить инфраструктуру | `docker-compose up -d` |
| Инициализировать БД | `python scripts/init_db.py` |
| Запустить CLI | `python main.py` |
| Запустить API | `uvicorn api.server:app --reload` |
| Запустить тесты | `pytest tests/ -v` |

---

## 📈 Статистика и метрики

Подробные метрики в:
- [SUMMARY.md](SUMMARY.md) - основные метрики
- [FINAL_SUMMARY_RU.md](FINAL_SUMMARY_RU.md) - полное резюме
- [PROJECT_FILES.md](PROJECT_FILES.md) - статистика файлов

---

## 🆘 Помощь

### Проблемы при запуске?
→ [QUICKSTART.md](QUICKSTART.md) раздел "Проблемы?"

### Вопросы по использованию?
→ [USAGE_GUIDE.md](USAGE_GUIDE.md) раздел "Troubleshooting"

### Хочу понять ошибку?
→ Смотрите логи: `logs/orchestrator.log`

### Хочу внести вклад?
→ [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 🗂️ Полная карта файлов

```
/workspace/
│
├── 📁 Код (22 файла)
│   ├── agents/ (7)
│   ├── orchestrator/ (2)
│   ├── knowledge_base/ (2)
│   ├── api/ (2)
│   ├── config/ (2)
│   ├── scripts/ (2)
│   ├── examples/ (2)
│   ├── tests/ (2)
│   └── utils/ (1)
│
├── 📝 Главные файлы (6)
│   ├── main.py
│   ├── requirements.txt
│   ├── docker-compose.yml
│   ├── Dockerfile
│   ├── .env.example
│   └── .gitignore
│
└── 📚 Документация (10)
    ├── START_HERE.md          ← Главная точка входа
    ├── NAVIGATION.md          ← Этот файл
    ├── QUICKSTART.md          ← Быстрый старт
    ├── README.md              ← Обзор проекта
    ├── USAGE_GUIDE.md         ← Руководство
    ├── ARCHITECTURE.md        ← Архитектура
    ├── DIAGRAMS.md            ← Диаграммы
    ├── SUMMARY.md             ← Резюме
    ├── FINAL_SUMMARY_RU.md    ← Полное резюме
    └── PROJECT_FILES.md       ← Список файлов

Всего: 38 файлов
```

---

## ✅ Checklist для начала работы

- [ ] Прочитал [START_HERE.md](START_HERE.md)
- [ ] Следовал [QUICKSTART.md](QUICKSTART.md)
- [ ] Установил зависимости
- [ ] Настроил `.env` файл
- [ ] Запустил Docker
- [ ] Инициализировал БД
- [ ] Запустил `python main.py`
- [ ] Система работает! 🎉

---

## 🎯 Следующие шаги

После успешного запуска:

1. ✅ Изучите [USAGE_GUIDE.md](USAGE_GUIDE.md)
2. ✅ Попробуйте примеры из `examples/`
3. ✅ Создайте свою миссию
4. ✅ Изучите API через Swagger UI
5. ✅ Прочитайте [ARCHITECTURE.md](ARCHITECTURE.md)
6. ✅ Создайте своего агента

---

## 🎉 Готово!

Вы знаете где что искать. Начинайте с [START_HERE.md](START_HERE.md)!

**Приятного использования! 🚀**
