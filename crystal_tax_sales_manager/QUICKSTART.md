# 🚀 Быстрый старт

## Что создано?

Полноценный **Digital Sales Manager** для проекта Crystal.Tax с:

✅ **Backend API** (FastAPI + Python)
- AI-powered чат-ассистент
- Управление лидами и CRM
- Email кампании
- Аналитика продаж
- REST API с автодокументацией

✅ **Frontend Dashboard** (React + TypeScript + Material-UI)
- Красивый дашборд с метриками
- Менеджер лидов с таблицей
- Чат-интерфейс с AI ботом
- Управление кампаниями
- Расширенная аналитика

✅ **Интеграции**
- Email (SendGrid)
- SMS (Twilio)
- Telegram Bot
- WhatsApp
- CRM (HubSpot, Salesforce)
- Платежи (Stripe)

## Запуск за 2 минуты

### 1. Backend

```bash
cd crystal_tax_sales_manager/backend
pip install -r requirements.txt
python main.py
```

✅ API запущен на `http://localhost:8000`
📚 Документация: `http://localhost:8000/docs`

### 2. Frontend

```bash
cd crystal_tax_sales_manager/frontend
npm install
npm start
```

✅ Dashboard доступен на `http://localhost:3000`

### 3. Тестирование чат-бота

Попробуйте спросить:
- "Какие у вас цены?"
- "Хочу заказать демо"
- "Как работает платформа?"
- "Расскажите про налоги на крипту"

## Основные возможности

### 1️⃣ AI Sales Assistant
Умный помощник, который:
- Отвечает на вопросы клиентов 24/7
- Квалифицирует лиды
- Назначает встречи
- Эскалирует горячие лиды

### 2️⃣ Lead Management
- Автоматический lead scoring
- Воронка продаж
- История контактов
- Сегментация по статусу

### 3️⃣ Email Campaigns
- Персонализированные рассылки
- A/B тестирование
- Автоматические follow-up
- Аналитика открытий/кликов

### 4️⃣ Analytics Dashboard
- Конверсионная воронка
- Время ответа
- ROI кампаний
- Источники лидов

## Структура проекта

```
crystal_tax_sales_manager/
├── backend/
│   ├── main.py              # Основной API сервер
│   ├── requirements.txt     # Python зависимости
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── App.tsx          # Главный компонент
│   │   ├── components/
│   │   │   ├── Dashboard.tsx
│   │   │   ├── LeadsManager.tsx
│   │   │   ├── ChatInterface.tsx
│   │   │   ├── CampaignManager.tsx
│   │   │   └── Analytics.tsx
│   │   └── main.tsx
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml       # Для Docker развертывания
├── .env.example            # Пример конфигурации
├── README.md               # Основная документация
├── DEPLOYMENT.md           # Инструкции по развертыванию
├── INTEGRATION_GUIDE.md    # Руководство по интеграциям
└── QUICKSTART.md          # Этот файл
```

## API Endpoints

### Лиды
- `POST /api/leads` - Создать лид
- `GET /api/leads` - Получить список лидов
- `GET /api/leads/{id}` - Получить конкретный лид
- `PUT /api/leads/{id}` - Обновить лид

### Чат
- `POST /api/chat` - Отправить сообщение AI ассистенту

### Аналитика
- `GET /api/metrics` - Получить метрики продаж

### Кампании
- `POST /api/campaigns` - Создать кампанию
- `GET /api/campaigns` - Список кампаний
- `POST /api/campaigns/{id}/send` - Запустить кампанию

## Примеры использования

### Создание лида через API

```bash
curl -X POST http://localhost:8000/api/leads \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Иван",
    "last_name": "Петров",
    "email": "ivan@example.com",
    "phone": "+7 900 123-45-67",
    "company": "Crypto Inc",
    "source": "website",
    "status": "new"
  }'
```

### Чат с AI ассистентом

```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Какие у вас цены?",
    "channel": "web"
  }'
```

## Настройка для продакшна

1. **Скопируйте .env файл:**
```bash
cp .env.example .env
```

2. **Добавьте API ключи:**
- OpenAI для AI ассистента
- SendGrid для email
- Twilio для SMS
- Telegram Bot Token

3. **Настройте базу данных:**
- PostgreSQL для хранения данных
- Redis для кэширования

4. **Запустите через Docker:**
```bash
docker-compose up -d
```

## Кастомизация

### Изменить ответы AI ассистента

Редактируйте методы в `backend/main.py`:
- `_handle_pricing_inquiry()` - ответы на вопросы о ценах
- `_handle_demo_request()` - обработка запросов демо
- `_handle_product_inquiry()` - информация о продукте

### Добавить новые метрики

Обновите компонент `frontend/src/components/Dashboard.tsx`

### Настроить email шаблоны

Создайте HTML шаблоны в `INTEGRATION_GUIDE.md`

## Поддержка

- 📧 Email: support@crystal.tax
- 💬 Telegram: @crystaltax_support
- 🐙 GitHub: github.com/crystal-tax/sales-manager

## Лицензия

MIT License - свободно используйте в своих проектах!

---

**Готово к работе!** 🎉

Теперь у вас есть полноценный digital sales manager с AI, аналитикой и автоматизацией для Crystal.Tax!
