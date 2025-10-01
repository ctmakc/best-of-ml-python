"""
Агент маркетинга для создания маркетинговых стратегий
"""

import json
from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..models import AgentTask, AgentType

class MarketingAgent(BaseAgent):
    """
    Агент для разработки маркетинговых стратегий и планов продвижения
    """
    
    def __init__(self):
        super().__init__(
            agent_id="marketing_001",
            agent_type=AgentType.MARKETING,
            name="Маркетолог",
            description="Специалист по маркетинговым стратегиям, digital-маркетингу и продвижению"
        )
        
        self.capabilities = [
            "Разработка маркетинговых стратегий",
            "Digital-маркетинг",
            "Контент-маркетинг",
            "SMM стратегии",
            "SEO оптимизация",
            "Рекламные кампании",
            "Брендинг"
        ]
        
        self.tools = [
            "Google Analytics",
            "Яндекс.Метрика",
            "Социальные сети",
            "Email-маркетинг",
            "Контекстная реклама",
            "SEO инструменты"
        ]
    
    async def _execute_core_logic(self, task: AgentTask) -> Dict[str, Any]:
        """
        Основная логика создания маркетинговой стратегии
        """
        business_plan = task.context.get("business_plan", {})
        market_research = task.context.get("market_research", {})
        
        # Создаем промпт для маркетинговой стратегии
        system_prompt = await self._create_marketing_prompt(business_plan, market_research)
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task.instruction}
        ]
        
        # Получаем результат от OpenAI
        response = await self._call_openai(messages, temperature=0.4)
        
        # Парсим и структурируем результат
        return await self._parse_marketing_strategy(response, business_plan, market_research)
    
    async def _create_marketing_prompt(self, business_plan: Dict[str, Any], market_research: Dict[str, Any]) -> str:
        """
        Создание промпта для маркетинговой стратегии
        """
        return f"""
        Ты опытный маркетинг-директор с 15-летним опытом в digital-маркетинге и брендинге.
        
        На основе бизнес-плана и исследования рынка создай комплексную маркетинговую стратегию.
        
        ИСХОДНЫЕ ДАННЫЕ:
        - Бизнес-план: {json.dumps(business_plan, ensure_ascii=False, indent=2)}
        - Исследование рынка: {json.dumps(market_research, ensure_ascii=False, indent=2)}
        
        Разработай маркетинговую стратегию со следующими компонентами:
        
        1. ПОЗИЦИОНИРОВАНИЕ И БРЕНДИНГ:
        - Уникальное торговое предложение (УТП)
        - Позиционирование на рынке
        - Брендинг и айдентика
        - Tone of voice
        - Ключевые сообщения
        
        2. ЦЕЛЕВАЯ АУДИТОРИЯ:
        - Детальные портреты целевых сегментов
        - Customer journey mapping
        - Точки контакта с клиентами
        - Поведенческие инсайты
        
        3. МАРКЕТИНГОВЫЕ КАНАЛЫ:
        - Digital-каналы (сайт, соцсети, email, контекст)
        - Offline-каналы (события, PR, партнерства)
        - Приоритизация каналов
        - Бюджет по каналам
        
        4. КОНТЕНТ-СТРАТЕГИЯ:
        - Контент-план на 3 месяца
        - Типы контента
        - Календарь публикаций
        - KPI для контента
        
        5. DIGITAL-МАРКЕТИНГ:
        - SEO стратегия
        - Контекстная реклама (Яндекс.Директ, Google Ads)
        - SMM стратегия
        - Email-маркетинг
        - Ретаргетинг
        
        6. БЮДЖЕТ И KPI:
        - Распределение маркетингового бюджета
        - Ключевые метрики (CAC, LTV, ROAS)
        - План по привлечению клиентов
        - Воронка продаж
        
        7. ПЛАН ЗАПУСКА:
        - Pre-launch активности
        - Launch кампания
        - Post-launch поддержка
        - Календарь мероприятий
        
        8. КОНКУРЕНТНАЯ СТРАТЕГИЯ:
        - Анализ маркетинга конкурентов
        - Дифференциация
        - Конкурентные преимущества
        - Защитные стратегии
        
        Предоставь результат в формате JSON с конкретными рекомендациями и планами действий.
        Учитывай специфику российского рынка и актуальные тренды.
        """
    
    async def _parse_marketing_strategy(self, response: str, business_plan: Dict[str, Any], market_research: Dict[str, Any]) -> Dict[str, Any]:
        """
        Парсинг и структурирование маркетинговой стратегии
        """
        try:
            # Извлекаем JSON из ответа
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response[start_idx:end_idx]
                parsed_data = json.loads(json_str)
            else:
                parsed_data = await self._create_fallback_strategy(response)
            
            # Структурируем результат
            result = {
                "positioning_branding": {
                    "unique_value_proposition": parsed_data.get("positioning_branding", {}).get("unique_value_proposition", ""),
                    "market_positioning": parsed_data.get("positioning_branding", {}).get("market_positioning", ""),
                    "brand_identity": parsed_data.get("positioning_branding", {}).get("brand_identity", {}),
                    "tone_of_voice": parsed_data.get("positioning_branding", {}).get("tone_of_voice", ""),
                    "key_messages": parsed_data.get("positioning_branding", {}).get("key_messages", [])
                },
                "target_audience": {
                    "segments": parsed_data.get("target_audience", {}).get("segments", []),
                    "customer_journey": parsed_data.get("target_audience", {}).get("customer_journey", {}),
                    "touchpoints": parsed_data.get("target_audience", {}).get("touchpoints", []),
                    "behavioral_insights": parsed_data.get("target_audience", {}).get("behavioral_insights", [])
                },
                "marketing_channels": {
                    "digital_channels": parsed_data.get("marketing_channels", {}).get("digital_channels", []),
                    "offline_channels": parsed_data.get("marketing_channels", {}).get("offline_channels", []),
                    "channel_priorities": parsed_data.get("marketing_channels", {}).get("channel_priorities", {}),
                    "budget_allocation": parsed_data.get("marketing_channels", {}).get("budget_allocation", {})
                },
                "content_strategy": {
                    "content_plan": parsed_data.get("content_strategy", {}).get("content_plan", {}),
                    "content_types": parsed_data.get("content_strategy", {}).get("content_types", []),
                    "publishing_calendar": parsed_data.get("content_strategy", {}).get("publishing_calendar", {}),
                    "content_kpis": parsed_data.get("content_strategy", {}).get("content_kpis", [])
                },
                "digital_marketing": {
                    "seo_strategy": parsed_data.get("digital_marketing", {}).get("seo_strategy", {}),
                    "paid_advertising": parsed_data.get("digital_marketing", {}).get("paid_advertising", {}),
                    "social_media": parsed_data.get("digital_marketing", {}).get("social_media", {}),
                    "email_marketing": parsed_data.get("digital_marketing", {}).get("email_marketing", {}),
                    "retargeting": parsed_data.get("digital_marketing", {}).get("retargeting", {})
                },
                "budget_kpis": {
                    "total_budget": parsed_data.get("budget_kpis", {}).get("total_budget", 0),
                    "budget_distribution": parsed_data.get("budget_kpis", {}).get("budget_distribution", {}),
                    "key_metrics": parsed_data.get("budget_kpis", {}).get("key_metrics", {}),
                    "customer_acquisition": parsed_data.get("budget_kpis", {}).get("customer_acquisition", {}),
                    "sales_funnel": parsed_data.get("budget_kpis", {}).get("sales_funnel", {})
                },
                "launch_plan": {
                    "pre_launch": parsed_data.get("launch_plan", {}).get("pre_launch", []),
                    "launch_campaign": parsed_data.get("launch_plan", {}).get("launch_campaign", {}),
                    "post_launch": parsed_data.get("launch_plan", {}).get("post_launch", []),
                    "event_calendar": parsed_data.get("launch_plan", {}).get("event_calendar", [])
                },
                "competitive_strategy": {
                    "competitor_analysis": parsed_data.get("competitive_strategy", {}).get("competitor_analysis", {}),
                    "differentiation": parsed_data.get("competitive_strategy", {}).get("differentiation", []),
                    "competitive_advantages": parsed_data.get("competitive_strategy", {}).get("competitive_advantages", []),
                    "defensive_strategies": parsed_data.get("competitive_strategy", {}).get("defensive_strategies", [])
                },
                "implementation": {
                    "quick_wins": parsed_data.get("implementation", {}).get("quick_wins", []),
                    "90_day_plan": parsed_data.get("implementation", {}).get("90_day_plan", []),
                    "required_resources": parsed_data.get("implementation", {}).get("required_resources", []),
                    "success_metrics": parsed_data.get("implementation", {}).get("success_metrics", [])
                },
                "metadata": {
                    "created_date": "2024-01-01",
                    "version": "1.0",
                    "confidence_level": 0.85,
                    "review_required": False
                }
            }
            
            return result
            
        except Exception as e:
            return await self._create_error_fallback(str(e))
    
    async def _create_fallback_strategy(self, response: str) -> Dict[str, Any]:
        """
        Создание базовой стратегии при ошибке парсинга
        """
        return {
            "positioning_branding": {
                "unique_value_proposition": "Требует дополнительной проработки",
                "market_positioning": "Премиум сегмент",
                "key_messages": ["Качество", "Инновации", "Клиентоориентированность"]
            },
            "marketing_channels": {
                "digital_channels": ["Сайт", "Социальные сети", "Email", "Контекстная реклама"],
                "budget_allocation": {
                    "digital": 70,
                    "offline": 30
                }
            },
            "launch_plan": {
                "pre_launch": ["Создание сайта", "Настройка аналитики", "Подготовка контента"],
                "launch_campaign": {"duration": "30 дней", "budget": 100000}
            },
            "raw_response": response
        }
    
    async def _create_error_fallback(self, error: str) -> Dict[str, Any]:
        """
        Создание результата при ошибке
        """
        return {
            "error": f"Ошибка при создании маркетинговой стратегии: {error}",
            "positioning_branding": {
                "status": "requires_additional_work"
            },
            "recommendations": [
                "Провести дополнительное исследование целевой аудитории",
                "Проанализировать маркетинговые активности конкурентов",
                "Определить оптимальные каналы продвижения",
                "Разработать детальный контент-план"
            ]
        }