# Инструкция по развертыванию

## Локальное развертывание

### Вариант 1: Без Docker

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Backend будет доступен на `http://localhost:8000`

#### Frontend

```bash
cd frontend
npm install
npm start
```

Frontend будет доступен на `http://localhost:3000`

### Вариант 2: С Docker

```bash
docker-compose up -d
```

Это запустит все сервисы:
- Backend API: `http://localhost:8000`
- Frontend: `http://localhost:3000`
- PostgreSQL: `localhost:5432`
- Redis: `localhost:6379`

## Конфигурация

1. Скопируйте `.env.example` в `.env`:
```bash
cp .env.example .env
```

2. Заполните необходимые API ключи:
- `OPENAI_API_KEY` - для AI ассистента
- `SENDGRID_API_KEY` - для email рассылок
- `TWILIO_*` - для SMS уведомлений
- `TELEGRAM_BOT_TOKEN` - для Telegram интеграции

## Производственное развертывание

### Backend (Heroku/Railway/Render)

1. Установите PostgreSQL и Redis
2. Настройте переменные окружения
3. Запустите миграции БД
4. Разверните приложение

### Frontend (Vercel/Netlify)

1. Подключите GitHub репозиторий
2. Установите переменную `VITE_API_URL`
3. Deploy автоматически запустится

## API Документация

После запуска backend, документация доступна:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Тестирование

### Backend
```bash
cd backend
pytest
```

### Frontend
```bash
cd frontend
npm test
```

## Мониторинг

Рекомендуемые инструменты:
- **Sentry** - отслеживание ошибок
- **DataDog** - мониторинг производительности
- **LogRocket** - session replay для frontend

## Масштабирование

### Горизонтальное масштабирование
- Используйте несколько инстансов backend за load balancer
- Redis для shared state между инстансами
- PostgreSQL с репликацией для чтения

### Оптимизация
- Включите кэширование Redis для частых запросов
- Используйте CDN для статических файлов frontend
- Настройте индексы БД для критичных запросов

## Безопасность

1. Используйте HTTPS в production
2. Настройте CORS правильно
3. Регулярно обновляйте зависимости
4. Используйте секреты менеджер (AWS Secrets Manager, Vault)
5. Включите rate limiting на API endpoints

## Бэкапы

Настройте автоматические бэкапы:
- PostgreSQL - ежедневные snapshots
- Redis - RDB snapshots
- Логи - централизованное хранение (CloudWatch, Papertrail)

## Поддержка

Для вопросов и поддержки:
- Email: support@crystal.tax
- Telegram: @crystaltax_support
- GitHub Issues: github.com/crystal-tax/sales-manager
