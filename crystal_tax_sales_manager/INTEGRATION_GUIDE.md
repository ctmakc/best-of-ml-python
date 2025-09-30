# Руководство по интеграции

## Интеграция с CRM

### HubSpot

```python
from hubspot import HubSpot
from hubspot.crm.contacts import SimplePublicObjectInput

api_client = HubSpot(api_key='YOUR_API_KEY')

def sync_lead_to_hubspot(lead):
    properties = {
        "email": lead.email,
        "firstname": lead.first_name,
        "lastname": lead.last_name,
        "phone": lead.phone,
        "company": lead.company,
        "jobtitle": lead.position,
    }
    
    simple_public_object_input = SimplePublicObjectInput(properties=properties)
    api_response = api_client.crm.contacts.basic_api.create(
        simple_public_object_input=simple_public_object_input
    )
    return api_response
```

### Salesforce

```python
from simple_salesforce import Salesforce

sf = Salesforce(
    username='YOUR_USERNAME',
    password='YOUR_PASSWORD',
    security_token='YOUR_TOKEN'
)

def sync_lead_to_salesforce(lead):
    result = sf.Lead.create({
        'FirstName': lead.first_name,
        'LastName': lead.last_name,
        'Email': lead.email,
        'Phone': lead.phone,
        'Company': lead.company or 'Unknown',
        'Title': lead.position,
        'LeadSource': lead.source,
        'Status': 'Open - Not Contacted'
    })
    return result
```

## Интеграция с мессенджерами

### Telegram Bot

```python
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        'Здравствуйте! Я бот Crystal.Tax. Чем могу помочь?'
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    
    # Process with AI assistant
    response = await sales_assistant.process_message(user_message)
    
    await update.message.reply_text(response.response)

def run_telegram_bot():
    application = Application.builder().token("YOUR_BOT_TOKEN").build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    application.run_polling()
```

### WhatsApp (Twilio)

```python
from twilio.rest import Client

account_sid = 'YOUR_ACCOUNT_SID'
auth_token = 'YOUR_AUTH_TOKEN'
client = Client(account_sid, auth_token)

def send_whatsapp_message(to_number, message):
    message = client.messages.create(
        from_='whatsapp:+14155238886',
        body=message,
        to=f'whatsapp:{to_number}'
    )
    return message.sid
```

## Email интеграция

### SendGrid

```python
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

def send_email(to_email, subject, html_content):
    message = Mail(
        from_email='noreply@crystal.tax',
        to_emails=to_email,
        subject=subject,
        html_content=html_content
    )
    
    sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
    response = sg.send(message)
    return response
```

### Email Templates

```html
<!-- welcome_email.html -->
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: Arial, sans-serif; }
        .header { background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); 
                  color: white; padding: 20px; text-align: center; }
        .content { padding: 20px; }
        .button { background-color: #6366f1; color: white; padding: 12px 24px; 
                  text-decoration: none; border-radius: 5px; display: inline-block; }
    </style>
</head>
<body>
    <div class="header">
        <h1>💎 Добро пожаловать в Crystal.Tax!</h1>
    </div>
    <div class="content">
        <p>Здравствуйте, {{first_name}}!</p>
        
        <p>Спасибо за интерес к Crystal.Tax. Мы рады помочь вам с налоговым учетом криптовалют.</p>
        
        <p>Что дальше?</p>
        <ul>
            <li>Изучите возможности платформы</li>
            <li>Закажите персональную демонстрацию</li>
            <li>Получите консультацию специалиста</li>
        </ul>
        
        <p style="text-align: center;">
            <a href="https://crystal.tax/demo" class="button">Заказать демо</a>
        </p>
        
        <p>С уважением,<br>Команда Crystal.Tax</p>
    </div>
</body>
</html>
```

## Webhook endpoints

### Для входящих лидов

```python
@app.post("/webhook/lead")
async def webhook_lead(request: dict, background_tasks: BackgroundTasks):
    """Webhook для получения лидов из внешних источников"""
    
    lead = Lead(
        first_name=request.get('first_name'),
        last_name=request.get('last_name'),
        email=request.get('email'),
        phone=request.get('phone'),
        source=LeadSource.WEBSITE,
        status=LeadStatus.NEW
    )
    
    # Save lead
    lead.id = f"lead_{len(leads_db) + 1}"
    lead.created_at = datetime.now()
    leads_db[lead.id] = lead
    
    # Process in background
    background_tasks.add_task(process_new_lead, lead)
    
    return {"status": "success", "lead_id": lead.id}

async def process_new_lead(lead: Lead):
    """Process new lead asynchronously"""
    # Send welcome email
    await send_welcome_email(lead)
    
    # Notify sales team if high score
    if lead.score > 70:
        await notify_sales_team(lead.id)
    
    # Sync to CRM
    await sync_to_crm(lead)
```

## Analytics интеграция

### Google Analytics

```javascript
// frontend/src/analytics.ts
export const trackEvent = (category: string, action: string, label?: string) => {
  if (window.gtag) {
    window.gtag('event', action, {
      event_category: category,
      event_label: label,
    });
  }
};

// Usage
trackEvent('Lead', 'Created', 'Website Form');
trackEvent('Chat', 'Message Sent', 'Product Inquiry');
```

### Mixpanel

```python
from mixpanel import Mixpanel

mp = Mixpanel("YOUR_PROJECT_TOKEN")

def track_lead_event(lead_id, event_name, properties=None):
    mp.track(lead_id, event_name, properties or {})

# Usage
track_lead_event(lead.id, 'Lead Created', {
    'source': lead.source,
    'score': lead.score,
    'company': lead.company
})
```

## Платежные системы

### Stripe

```python
import stripe

stripe.api_key = "YOUR_STRIPE_SECRET_KEY"

def create_checkout_session(lead, plan):
    session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price': plan.stripe_price_id,
            'quantity': 1,
        }],
        mode='subscription',
        success_url='https://crystal.tax/success?session_id={CHECKOUT_SESSION_ID}',
        cancel_url='https://crystal.tax/cancel',
        customer_email=lead.email,
        client_reference_id=lead.id,
    )
    return session
```

## Календарь интеграция

### Google Calendar

```python
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

def schedule_demo(lead, datetime_str):
    creds = Credentials.from_authorized_user_file('token.json')
    service = build('calendar', 'v3', credentials=creds)
    
    event = {
        'summary': f'Demo for {lead.first_name} {lead.last_name}',
        'description': f'Product demo for {lead.company}',
        'start': {
            'dateTime': datetime_str,
            'timeZone': 'Europe/Moscow',
        },
        'end': {
            'dateTime': datetime_str,  # +1 hour
            'timeZone': 'Europe/Moscow',
        },
        'attendees': [
            {'email': lead.email},
        ],
    }
    
    event = service.events().insert(calendarId='primary', body=event).execute()
    return event
```

## API Authentication

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt

security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(
            credentials.credentials,
            SECRET_KEY,
            algorithms=["HS256"]
        )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials"
        )

# Protected endpoint
@app.get("/api/protected")
async def protected_route(token_data = Depends(verify_token)):
    return {"message": "Access granted", "user": token_data}
```

## Webhooks для событий

```python
import httpx

async def send_webhook(url: str, event: str, data: dict):
    """Send webhook notification to external service"""
    payload = {
        "event": event,
        "timestamp": datetime.now().isoformat(),
        "data": data
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url, json=payload, timeout=5.0)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Webhook failed: {e}")
            return False

# Usage
await send_webhook(
    "https://your-app.com/webhook",
    "lead.created",
    {"lead_id": lead.id, "email": lead.email}
)
```
