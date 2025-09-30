"""
Crystal.Tax Digital Sales Manager - Backend API
Main FastAPI application
"""
from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from enum import Enum
import asyncio
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Crystal.Tax Sales Manager API",
    description="Digital Sales Manager for Crystal.Tax",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Models
class LeadStatus(str, Enum):
    NEW = "new"
    CONTACTED = "contacted"
    QUALIFIED = "qualified"
    PROPOSAL = "proposal"
    NEGOTIATION = "negotiation"
    CLOSED_WON = "closed_won"
    CLOSED_LOST = "closed_lost"


class LeadSource(str, Enum):
    WEBSITE = "website"
    REFERRAL = "referral"
    SOCIAL_MEDIA = "social_media"
    EMAIL_CAMPAIGN = "email_campaign"
    ORGANIC = "organic"
    PAID_ADS = "paid_ads"


class Lead(BaseModel):
    id: Optional[str] = None
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    company: Optional[str] = None
    position: Optional[str] = None
    source: LeadSource
    status: LeadStatus = LeadStatus.NEW
    score: int = 0
    notes: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    last_contact: Optional[datetime] = None


class Message(BaseModel):
    id: Optional[str] = None
    lead_id: str
    channel: str  # email, chat, telegram, whatsapp
    direction: str  # inbound, outbound
    content: str
    timestamp: Optional[datetime] = None
    automated: bool = False


class SalesMetrics(BaseModel):
    total_leads: int
    qualified_leads: int
    conversion_rate: float
    avg_deal_size: float
    revenue_this_month: float
    pipeline_value: float
    response_time_avg: float
    follow_up_rate: float


class ChatRequest(BaseModel):
    lead_id: Optional[str] = None
    message: str
    channel: str = "chat"


class ChatResponse(BaseModel):
    response: str
    lead_id: Optional[str] = None
    next_action: Optional[str] = None
    should_escalate: bool = False


class EmailCampaign(BaseModel):
    id: Optional[str] = None
    name: str
    subject: str
    template: str
    target_audience: Dict[str, Any]
    scheduled_at: Optional[datetime] = None
    status: str = "draft"


# In-memory storage (replace with real database in production)
leads_db: Dict[str, Lead] = {}
messages_db: List[Message] = []
campaigns_db: Dict[str, EmailCampaign] = {}


# AI Sales Assistant
class SalesAssistant:
    """AI-powered sales assistant for customer interactions"""
    
    def __init__(self):
        self.conversation_history = {}
    
    async def process_message(self, message: str, lead_id: Optional[str] = None) -> ChatResponse:
        """Process incoming message and generate intelligent response"""
        
        # Analyze message intent
        intent = self._analyze_intent(message.lower())
        
        # Generate contextual response
        if "цена" in message.lower() or "стоимость" in message.lower() or "price" in message.lower():
            response = self._handle_pricing_inquiry(lead_id)
        elif "демо" in message.lower() or "demo" in message.lower():
            response = self._handle_demo_request(lead_id)
        elif "как работает" in message.lower() or "how does it work" in message.lower():
            response = self._handle_product_inquiry()
        elif "налог" in message.lower() or "tax" in message.lower():
            response = self._handle_tax_inquiry()
        else:
            response = self._generate_general_response(message, lead_id)
        
        # Update lead score if applicable
        if lead_id and lead_id in leads_db:
            await self._update_lead_score(lead_id, intent)
        
        return response
    
    def _analyze_intent(self, message: str) -> str:
        """Analyze user intent from message"""
        if any(word in message for word in ["купить", "заказать", "buy", "purchase"]):
            return "purchase_intent"
        elif any(word in message for word in ["цена", "стоимость", "price", "cost"]):
            return "pricing_inquiry"
        elif any(word in message for word in ["демо", "demo", "попробовать", "trial"]):
            return "demo_request"
        elif any(word in message for word in ["вопрос", "помощь", "question", "help"]):
            return "support_request"
        return "general_inquiry"
    
    def _handle_pricing_inquiry(self, lead_id: Optional[str]) -> ChatResponse:
        """Handle pricing inquiries"""
        response_text = """
🏷️ **Тарифные планы Crystal.Tax**

**Starter** - 5,000₽/месяц
- До 100 транзакций
- Базовая налоговая отчетность
- Email поддержка

**Professional** - 15,000₽/месяц
- До 1,000 транзакций
- Расширенная аналитика
- Приоритетная поддержка
- API доступ

**Enterprise** - от 50,000₽/месяц
- Неограниченные транзакции
- Персональный менеджер
- Кастомизация под ваши процессы
- Интеграция с 1С

Хотите обсудить подходящий для вас тариф? Могу организовать звонок со специалистом.
        """.strip()
        
        return ChatResponse(
            response=response_text,
            lead_id=lead_id,
            next_action="schedule_call",
            should_escalate=False
        )
    
    def _handle_demo_request(self, lead_id: Optional[str]) -> ChatResponse:
        """Handle demo requests"""
        response_text = """
✨ Отлично! Буду рад показать вам Crystal.Tax в действии.

Я могу организовать персональную демонстрацию на удобное для вас время. 
Демо включает:
- Обзор всех возможностей платформы
- Разбор вашего конкретного кейса
- Ответы на все вопросы
- Расчет ROI для вашего бизнеса

Когда вам будет удобно? Предлагаю несколько вариантов:
- Завтра в 14:00
- Послезавтра в 11:00
- Пятница в 15:00

Или предложите свое время!
        """.strip()
        
        return ChatResponse(
            response=response_text,
            lead_id=lead_id,
            next_action="schedule_demo",
            should_escalate=True
        )
    
    def _handle_product_inquiry(self) -> ChatResponse:
        """Handle product inquiries"""
        response_text = """
💎 **Crystal.Tax** - это умная платформа для автоматизации налогового учета криптовалютных операций.

**Как работает:**

1. **Интеграция** - Подключите ваши биржи и кошельки (одним кликом)
2. **Автоматический импорт** - Система загружает все транзакции
3. **Расчет налогов** - Алгоритмы рассчитывают налоговую базу по методу FIFO/LIFO
4. **Отчетность** - Формируем декларации в формате ФНС
5. **Оптимизация** - Подсказываем как легально снизить налоги

Поддерживаем 100+ бирж и 10,000+ токенов.

Что вас интересует подробнее?
        """.strip()
        
        return ChatResponse(
            response=response_text,
            next_action="provide_more_info"
        )
    
    def _handle_tax_inquiry(self) -> ChatResponse:
        """Handle tax-specific inquiries"""
        response_text = """
📊 **Налогообложение криптовалют в РФ**

Crystal.Tax помогает корректно рассчитать:

- **НДФЛ 13%** - при продаже/обмене криптовалюты
- **НДС** - для юридических лиц при операциях с NFT
- **Налог на прибыль** - для организаций

**Ключевые моменты:**
✓ Автоматический расчет налоговой базы
✓ Учет комиссий и расходов
✓ Правильное применение метода FIFO
✓ Формирование подтверждающих документов

Поможем избежать штрафов и пеней от ФНС!

Нужна консультация по вашей конкретной ситуации?
        """.strip()
        
        return ChatResponse(
            response=response_text,
            next_action="offer_consultation"
        )
    
    def _generate_general_response(self, message: str, lead_id: Optional[str]) -> ChatResponse:
        """Generate general response"""
        response_text = """
Спасибо за ваш вопрос! 

Я - цифровой ассистент Crystal.Tax. Помогу вам с:
• Информацией о платформе
• Ценами и тарифах
• Организацией демонстрации
• Вопросами по налогообложению криптовалют

Что именно вас интересует?
        """.strip()
        
        return ChatResponse(
            response=response_text,
            lead_id=lead_id
        )
    
    async def _update_lead_score(self, lead_id: str, intent: str):
        """Update lead score based on interaction"""
        if lead_id in leads_db:
            score_delta = {
                "purchase_intent": 20,
                "demo_request": 15,
                "pricing_inquiry": 10,
                "support_request": 5,
                "general_inquiry": 2
            }
            leads_db[lead_id].score += score_delta.get(intent, 0)
            leads_db[lead_id].last_contact = datetime.now()
            logger.info(f"Updated lead {lead_id} score to {leads_db[lead_id].score}")


# Initialize AI assistant
sales_assistant = SalesAssistant()


# API Endpoints

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "Crystal.Tax Sales Manager",
        "status": "active",
        "version": "1.0.0"
    }


@app.post("/api/leads", response_model=Lead)
async def create_lead(lead: Lead, background_tasks: BackgroundTasks):
    """Create a new lead"""
    lead.id = f"lead_{len(leads_db) + 1}"
    lead.created_at = datetime.now()
    lead.updated_at = datetime.now()
    
    # Calculate initial lead score
    lead.score = calculate_lead_score(lead)
    
    leads_db[lead.id] = lead
    
    # Send welcome email in background
    background_tasks.add_task(send_welcome_email, lead)
    
    logger.info(f"Created new lead: {lead.id} - {lead.email}")
    
    return lead


@app.get("/api/leads", response_model=List[Lead])
async def get_leads(
    status: Optional[LeadStatus] = None,
    min_score: Optional[int] = None
):
    """Get all leads with optional filtering"""
    leads = list(leads_db.values())
    
    if status:
        leads = [l for l in leads if l.status == status]
    
    if min_score:
        leads = [l for l in leads if l.score >= min_score]
    
    return leads


@app.get("/api/leads/{lead_id}", response_model=Lead)
async def get_lead(lead_id: str):
    """Get specific lead by ID"""
    if lead_id not in leads_db:
        raise HTTPException(status_code=404, detail="Lead not found")
    return leads_db[lead_id]


@app.put("/api/leads/{lead_id}", response_model=Lead)
async def update_lead(lead_id: str, lead_update: Lead):
    """Update lead information"""
    if lead_id not in leads_db:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    lead_update.id = lead_id
    lead_update.updated_at = datetime.now()
    leads_db[lead_id] = lead_update
    
    logger.info(f"Updated lead: {lead_id}")
    
    return lead_update


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, background_tasks: BackgroundTasks):
    """Process chat message with AI assistant"""
    
    # Log incoming message
    message = Message(
        id=f"msg_{len(messages_db) + 1}",
        lead_id=request.lead_id or "anonymous",
        channel=request.channel,
        direction="inbound",
        content=request.message,
        timestamp=datetime.now(),
        automated=False
    )
    messages_db.append(message)
    
    # Process with AI
    response = await sales_assistant.process_message(
        request.message,
        request.lead_id
    )
    
    # Log outgoing message
    response_message = Message(
        id=f"msg_{len(messages_db) + 1}",
        lead_id=request.lead_id or "anonymous",
        channel=request.channel,
        direction="outbound",
        content=response.response,
        timestamp=datetime.now(),
        automated=True
    )
    messages_db.append(response_message)
    
    # If should escalate, notify sales team
    if response.should_escalate and request.lead_id:
        background_tasks.add_task(notify_sales_team, request.lead_id)
    
    return response


@app.get("/api/metrics", response_model=SalesMetrics)
async def get_metrics():
    """Get sales metrics and analytics"""
    leads = list(leads_db.values())
    
    qualified = [l for l in leads if l.status in [
        LeadStatus.QUALIFIED,
        LeadStatus.PROPOSAL,
        LeadStatus.NEGOTIATION,
        LeadStatus.CLOSED_WON
    ]]
    
    won = [l for l in leads if l.status == LeadStatus.CLOSED_WON]
    
    # Calculate metrics
    total_leads = len(leads)
    qualified_count = len(qualified)
    conversion_rate = (len(won) / total_leads * 100) if total_leads > 0 else 0
    
    # Mock values for demonstration
    avg_deal_size = 25000.0
    revenue_this_month = len(won) * avg_deal_size
    pipeline_value = len(qualified) * avg_deal_size * 0.5
    response_time_avg = 2.5  # hours
    follow_up_rate = 85.0  # percentage
    
    return SalesMetrics(
        total_leads=total_leads,
        qualified_leads=qualified_count,
        conversion_rate=round(conversion_rate, 2),
        avg_deal_size=avg_deal_size,
        revenue_this_month=revenue_this_month,
        pipeline_value=pipeline_value,
        response_time_avg=response_time_avg,
        follow_up_rate=follow_up_rate
    )


@app.post("/api/campaigns", response_model=EmailCampaign)
async def create_campaign(campaign: EmailCampaign):
    """Create email campaign"""
    campaign.id = f"campaign_{len(campaigns_db) + 1}"
    campaigns_db[campaign.id] = campaign
    
    logger.info(f"Created campaign: {campaign.id} - {campaign.name}")
    
    return campaign


@app.get("/api/campaigns", response_model=List[EmailCampaign])
async def get_campaigns():
    """Get all campaigns"""
    return list(campaigns_db.values())


@app.post("/api/campaigns/{campaign_id}/send")
async def send_campaign(campaign_id: str, background_tasks: BackgroundTasks):
    """Send email campaign to target audience"""
    if campaign_id not in campaigns_db:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    campaign = campaigns_db[campaign_id]
    
    # Find target leads
    target_leads = filter_leads_by_criteria(campaign.target_audience)
    
    # Send emails in background
    background_tasks.add_task(send_campaign_emails, campaign, target_leads)
    
    campaign.status = "sending"
    
    return {
        "message": f"Campaign {campaign_id} is being sent to {len(target_leads)} leads",
        "target_count": len(target_leads)
    }


# Helper functions

def calculate_lead_score(lead: Lead) -> int:
    """Calculate initial lead score based on lead data"""
    score = 0
    
    # Source scoring
    source_scores = {
        LeadSource.REFERRAL: 30,
        LeadSource.WEBSITE: 20,
        LeadSource.SOCIAL_MEDIA: 15,
        LeadSource.EMAIL_CAMPAIGN: 10,
        LeadSource.ORGANIC: 10,
        LeadSource.PAID_ADS: 5
    }
    score += source_scores.get(lead.source, 0)
    
    # Company indicates B2B lead
    if lead.company:
        score += 20
    
    # Position indicates decision maker
    if lead.position and any(title in lead.position.lower() for title in ["ceo", "cfo", "founder", "director"]):
        score += 15
    
    return score


async def send_welcome_email(lead: Lead):
    """Send welcome email to new lead"""
    logger.info(f"Sending welcome email to {lead.email}")
    # Implement actual email sending logic
    await asyncio.sleep(1)  # Simulate email sending


async def notify_sales_team(lead_id: str):
    """Notify sales team about hot lead"""
    logger.info(f"Notifying sales team about hot lead: {lead_id}")
    # Implement notification logic (Slack, email, etc.)


def filter_leads_by_criteria(criteria: Dict[str, Any]) -> List[Lead]:
    """Filter leads based on campaign criteria"""
    leads = list(leads_db.values())
    
    if "min_score" in criteria:
        leads = [l for l in leads if l.score >= criteria["min_score"]]
    
    if "status" in criteria:
        leads = [l for l in leads if l.status == criteria["status"]]
    
    if "source" in criteria:
        leads = [l for l in leads if l.source == criteria["source"]]
    
    return leads


async def send_campaign_emails(campaign: EmailCampaign, leads: List[Lead]):
    """Send campaign emails to leads"""
    for lead in leads:
        logger.info(f"Sending campaign {campaign.id} to {lead.email}")
        await asyncio.sleep(0.1)  # Simulate email sending
    
    campaigns_db[campaign.id].status = "sent"


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
