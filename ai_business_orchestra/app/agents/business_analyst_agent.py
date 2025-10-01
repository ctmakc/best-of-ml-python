"""
Агент бизнес-аналитика для создания бизнес-планов
"""

import json
from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..models import AgentTask, AgentType

class BusinessAnalystAgent(BaseAgent):
    """
    Агент для создания бизнес-планов и финансового моделирования
    """
    
    def __init__(self):
        super().__init__(
            agent_id="business_analyst_001",
            agent_type=AgentType.BUSINESS_ANALYST,
            name="Бизнес-аналитик",
            description="Специалист по созданию бизнес-планов, финансовому моделированию и анализу рисков"
        )
        
        self.capabilities = [
            "Создание бизнес-планов",
            "Финансовое моделирование",
            "Анализ рисков",
            "ROI расчеты",
            "Планирование ресурсов",
            "Стратегическое планирование"
        ]
        
        self.tools = [
            "Финансовые модели",
            "Шаблоны бизнес-планов",
            "Инструменты анализа рисков",
            "Калькуляторы ROI"
        ]
    
    async def _execute_core_logic(self, task: AgentTask) -> Dict[str, Any]:
        """
        Основная логика создания бизнес-плана
        """
        market_research = task.context.get("market_research", {})
        business_request = task.context.get("business_request", {})
        
        # Создаем промпт для бизнес-плана
        system_prompt = await self._create_business_plan_prompt(market_research, business_request)
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task.instruction}
        ]
        
        # Получаем результат от OpenAI
        response = await self._call_openai(messages, temperature=0.2)
        
        # Парсим и структурируем результат
        return await self._parse_business_plan(response, business_request, market_research)
    
    async def _create_business_plan_prompt(self, market_research: Dict[str, Any], business_request: Dict[str, Any]) -> str:
        """
        Создание промпта для бизнес-плана
        """
        industry = business_request.get("industry", "")
        budget = business_request.get("budget", 0)
        timeline = business_request.get("timeline", "")
        
        return f"""
        Ты опытный бизнес-консультант с MBA и 20-летним опытом создания успешных бизнес-планов.
        
        На основе исследования рынка создай детальный бизнес-план для бизнеса в сфере "{industry}".
        
        ИСХОДНЫЕ ДАННЫЕ:
        - Бюджет: {budget} рублей
        - Временные рамки: {timeline}
        - Данные исследования рынка: {json.dumps(market_research, ensure_ascii=False, indent=2)}
        
        Создай бизнес-план со следующими разделами:
        
        1. РЕЗЮМЕ ПРОЕКТА:
        - Краткое описание бизнеса
        - Ключевые факторы успеха
        - Финансовые показатели
        - Потребность в инвестициях
        
        2. ОПИСАНИЕ БИЗНЕСА:
        - Миссия и видение
        - Продукты/услуги
        - Уникальное торговое предложение
        - Бизнес-модель
        
        3. АНАЛИЗ РЫНКА:
        - Размер и потенциал рынка
        - Целевые сегменты
        - Конкурентные преимущества
        - Позиционирование
        
        4. МАРКЕТИНГ И ПРОДАЖИ:
        - Маркетинговая стратегия
        - Каналы продаж
        - Ценовая политика
        - План продвижения
        
        5. ОПЕРАЦИОННЫЙ ПЛАН:
        - Производственный процесс
        - Поставщики и партнеры
        - Персонал и организация
        - Технологии и оборудование
        
        6. ФИНАНСОВЫЙ ПЛАН:
        - Стартовые инвестиции
        - Прогноз доходов и расходов
        - Денежные потоки
        - Точка безубыточности
        - ROI и окупаемость
        
        7. АНАЛИЗ РИСКОВ:
        - Основные риски
        - Меры по снижению рисков
        - Сценарии развития
        - План действий в кризисных ситуациях
        
        8. ПЛАН РЕАЛИЗАЦИИ:
        - Этапы запуска
        - Ключевые вехи
        - Ресурсы и бюджет
        - Команда проекта
        
        Предоставь результат в формате JSON с детальной проработкой каждого раздела.
        Используй реальные данные и расчеты для российского рынка.
        """
    
    async def _parse_business_plan(self, response: str, business_request: Dict[str, Any], market_research: Dict[str, Any]) -> Dict[str, Any]:
        """
        Парсинг и структурирование бизнес-плана
        """
        try:
            # Извлекаем JSON из ответа
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response[start_idx:end_idx]
                parsed_data = json.loads(json_str)
            else:
                parsed_data = await self._create_fallback_business_plan(response, business_request)
            
            # Структурируем результат
            result = {
                "executive_summary": {
                    "business_description": parsed_data.get("executive_summary", {}).get("business_description", ""),
                    "key_success_factors": parsed_data.get("executive_summary", {}).get("key_success_factors", []),
                    "financial_highlights": parsed_data.get("executive_summary", {}).get("financial_highlights", {}),
                    "investment_required": parsed_data.get("executive_summary", {}).get("investment_required", 0)
                },
                "business_description": {
                    "mission": parsed_data.get("business_description", {}).get("mission", ""),
                    "vision": parsed_data.get("business_description", {}).get("vision", ""),
                    "products_services": parsed_data.get("business_description", {}).get("products_services", []),
                    "unique_value_proposition": parsed_data.get("business_description", {}).get("unique_value_proposition", ""),
                    "business_model": parsed_data.get("business_description", {}).get("business_model", {})
                },
                "market_analysis": {
                    "market_size": parsed_data.get("market_analysis", {}).get("market_size", {}),
                    "target_segments": parsed_data.get("market_analysis", {}).get("target_segments", []),
                    "competitive_advantages": parsed_data.get("market_analysis", {}).get("competitive_advantages", []),
                    "positioning": parsed_data.get("market_analysis", {}).get("positioning", "")
                },
                "marketing_sales": {
                    "marketing_strategy": parsed_data.get("marketing_sales", {}).get("marketing_strategy", {}),
                    "sales_channels": parsed_data.get("marketing_sales", {}).get("sales_channels", []),
                    "pricing_policy": parsed_data.get("marketing_sales", {}).get("pricing_policy", {}),
                    "promotion_plan": parsed_data.get("marketing_sales", {}).get("promotion_plan", {})
                },
                "operational_plan": {
                    "production_process": parsed_data.get("operational_plan", {}).get("production_process", {}),
                    "suppliers_partners": parsed_data.get("operational_plan", {}).get("suppliers_partners", []),
                    "personnel_organization": parsed_data.get("operational_plan", {}).get("personnel_organization", {}),
                    "technology_equipment": parsed_data.get("operational_plan", {}).get("technology_equipment", [])
                },
                "financial_plan": {
                    "startup_investments": parsed_data.get("financial_plan", {}).get("startup_investments", {}),
                    "revenue_forecast": parsed_data.get("financial_plan", {}).get("revenue_forecast", {}),
                    "expense_forecast": parsed_data.get("financial_plan", {}).get("expense_forecast", {}),
                    "cash_flow": parsed_data.get("financial_plan", {}).get("cash_flow", {}),
                    "break_even_point": parsed_data.get("financial_plan", {}).get("break_even_point", {}),
                    "roi_payback": parsed_data.get("financial_plan", {}).get("roi_payback", {})
                },
                "risk_analysis": {
                    "main_risks": parsed_data.get("risk_analysis", {}).get("main_risks", []),
                    "risk_mitigation": parsed_data.get("risk_analysis", {}).get("risk_mitigation", []),
                    "scenarios": parsed_data.get("risk_analysis", {}).get("scenarios", {}),
                    "crisis_plan": parsed_data.get("risk_analysis", {}).get("crisis_plan", [])
                },
                "implementation_plan": {
                    "launch_stages": parsed_data.get("implementation_plan", {}).get("launch_stages", []),
                    "key_milestones": parsed_data.get("implementation_plan", {}).get("key_milestones", []),
                    "resources_budget": parsed_data.get("implementation_plan", {}).get("resources_budget", {}),
                    "project_team": parsed_data.get("implementation_plan", {}).get("project_team", [])
                },
                "appendices": {
                    "market_research_summary": market_research,
                    "financial_calculations": parsed_data.get("financial_calculations", {}),
                    "assumptions": parsed_data.get("assumptions", [])
                },
                "metadata": {
                    "created_date": "2024-01-01",
                    "version": "1.0",
                    "confidence_level": 0.9,
                    "review_required": False
                }
            }
            
            return result
            
        except Exception as e:
            return await self._create_error_fallback(str(e), business_request)
    
    async def _create_fallback_business_plan(self, response: str, business_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Создание базового бизнес-плана при ошибке парсинга
        """
        budget = business_request.get("budget", 500000)
        industry = business_request.get("industry", "")
        
        return {
            "executive_summary": {
                "business_description": f"Бизнес в сфере {industry}",
                "key_success_factors": ["Качественный продукт", "Эффективный маркетинг", "Опытная команда"],
                "financial_highlights": {
                    "projected_revenue_year_1": budget * 0.8,
                    "projected_profit_year_1": budget * 0.2,
                    "break_even_months": 12
                },
                "investment_required": budget
            },
            "raw_response": response
        }
    
    async def _create_error_fallback(self, error: str, business_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Создание результата при ошибке
        """
        return {
            "error": f"Ошибка при создании бизнес-плана: {error}",
            "executive_summary": {
                "business_description": "Требуется дополнительная проработка",
                "status": "draft_requires_review"
            },
            "recommendations": [
                "Провести дополнительный анализ рынка",
                "Уточнить финансовые параметры",
                "Проконсультироваться с экспертами отрасли"
            ]
        }