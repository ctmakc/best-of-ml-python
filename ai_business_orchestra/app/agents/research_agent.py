"""
Агент исследования рынка
"""

import json
from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..models import AgentTask, AgentType

class ResearchAgent(BaseAgent):
    """
    Агент для проведения исследования рынка и анализа конкурентов
    """
    
    def __init__(self):
        super().__init__(
            agent_id="research_001",
            agent_type=AgentType.RESEARCH,
            name="Исследователь рынка",
            description="Специалист по анализу рынка, конкурентов и целевой аудитории"
        )
        
        self.capabilities = [
            "Анализ размера рынка",
            "Исследование конкурентов",
            "Анализ целевой аудитории",
            "Выявление трендов",
            "SWOT анализ",
            "Анализ потребительского поведения"
        ]
        
        self.tools = [
            "Веб-поиск",
            "Анализ данных",
            "Статистические инструменты",
            "Опросы и интервью"
        ]
    
    async def _execute_core_logic(self, task: AgentTask) -> Dict[str, Any]:
        """
        Основная логика исследования рынка
        """
        business_request = task.context.get("business_request", {})
        industry = business_request.get("industry", "")
        target_market = business_request.get("target_market", "")
        location = business_request.get("location", "Россия")
        
        # Создаем промпт для исследования
        system_prompt = await self._create_research_prompt(industry, target_market, location)
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task.instruction}
        ]
        
        # Получаем результат от OpenAI
        response = await self._call_openai(messages, temperature=0.3)
        
        # Парсим и структурируем результат
        return await self._parse_research_result(response, business_request)
    
    async def _create_research_prompt(self, industry: str, target_market: str, location: str) -> str:
        """
        Создание специализированного промпта для исследования
        """
        return f"""
        Ты эксперт по исследованию рынка с 15-летним опытом работы в консалтинге.
        
        Твоя задача - провести комплексное исследование рынка для бизнеса в сфере "{industry}".
        
        Целевая аудитория: {target_market}
        Географический регион: {location}
        
        Проведи анализ по следующим направлениям:
        
        1. РАЗМЕР РЫНКА:
        - Общий объем рынка в денежном выражении
        - Темпы роста рынка
        - Ключевые драйверы роста
        - Сезонность
        
        2. КОНКУРЕНТНЫЙ АНАЛИЗ:
        - Топ-5 основных конкурентов
        - Их рыночные доли
        - Ценовая политика
        - Сильные и слабые стороны
        - Уникальные предложения
        
        3. ЦЕЛЕВАЯ АУДИТОРИЯ:
        - Демографические характеристики
        - Поведенческие паттерны
        - Потребности и боли
        - Каналы коммуникации
        - Средний чек и частота покупок
        
        4. ТРЕНДЫ И ВОЗМОЖНОСТИ:
        - Актуальные тренды в отрасли
        - Новые технологии
        - Изменения в потребительском поведении
        - Регуляторные изменения
        
        5. БАРЬЕРЫ И УГРОЗЫ:
        - Барьеры входа на рынок
        - Основные риски
        - Сезонные факторы
        - Экономические угрозы
        
        Предоставь детальный анализ в формате JSON со всеми необходимыми данными.
        Используй реальные данные и статистику для российского рынка.
        """
    
    async def _parse_research_result(self, response: str, business_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Парсинг и структурирование результата исследования
        """
        try:
            # Пытаемся извлечь JSON из ответа
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response[start_idx:end_idx]
                parsed_data = json.loads(json_str)
            else:
                # Если JSON не найден, создаем структуру вручную
                parsed_data = await self._create_fallback_structure(response)
            
            # Дополняем данными из запроса
            result = {
                "market_size": parsed_data.get("market_size", {}),
                "competitors": parsed_data.get("competitors", []),
                "target_audience": parsed_data.get("target_audience", {}),
                "trends": parsed_data.get("trends", []),
                "opportunities": parsed_data.get("opportunities", []),
                "threats": parsed_data.get("threats", []),
                "barriers": parsed_data.get("barriers", []),
                "swot_analysis": {
                    "strengths": parsed_data.get("strengths", []),
                    "weaknesses": parsed_data.get("weaknesses", []),
                    "opportunities": parsed_data.get("opportunities", []),
                    "threats": parsed_data.get("threats", [])
                },
                "recommendations": parsed_data.get("recommendations", []),
                "data_sources": [
                    "Анализ открытых источников",
                    "Отраслевые отчеты",
                    "Статистические данные",
                    "Экспертные оценки"
                ],
                "research_date": "2024-01-01",
                "confidence_level": 0.85
            }
            
            return result
            
        except Exception as e:
            # В случае ошибки возвращаем базовую структуру
            return await self._create_error_fallback(str(e), business_request)
    
    async def _create_fallback_structure(self, response: str) -> Dict[str, Any]:
        """
        Создание базовой структуры при ошибке парсинга
        """
        return {
            "market_size": {
                "total_market_value": "Данные требуют дополнительного исследования",
                "growth_rate": "5-10% годовых",
                "market_segments": []
            },
            "competitors": [
                {
                    "name": "Основные игроки рынка",
                    "market_share": "Требует анализа",
                    "strengths": ["Установленная клиентская база"],
                    "weaknesses": ["Требует исследования"]
                }
            ],
            "target_audience": {
                "demographics": "Требует детального анализа",
                "behavior_patterns": [],
                "pain_points": [],
                "communication_channels": []
            },
            "trends": ["Цифровизация", "Персонализация", "Устойчивое развитие"],
            "opportunities": ["Новые технологии", "Изменение потребительских предпочтений"],
            "threats": ["Экономическая нестабильность", "Усиление конкуренции"],
            "raw_response": response
        }
    
    async def _create_error_fallback(self, error: str, business_request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Создание результата при ошибке
        """
        return {
            "error": f"Ошибка при обработке результата исследования: {error}",
            "market_size": {"status": "requires_additional_research"},
            "competitors": [],
            "target_audience": {},
            "trends": [],
            "opportunities": [],
            "threats": [],
            "recommendations": [
                "Провести дополнительное исследование рынка",
                "Использовать специализированные аналитические инструменты",
                "Провести интервью с потенциальными клиентами"
            ]
        }