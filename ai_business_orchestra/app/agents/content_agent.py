"""
Агент создания контента
"""

import json
import os
from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..models import AgentTask, AgentType

class ContentAgent(BaseAgent):
    """
    Агент для создания контента, копирайтинга и маркетинговых материалов
    """
    
    def __init__(self):
        super().__init__(
            agent_id="content_001",
            agent_type=AgentType.CONTENT,
            name="Контент-менеджер",
            description="Специалист по созданию контента, копирайтингу и маркетинговым материалам"
        )
        
        self.capabilities = [
            "Копирайтинг",
            "Создание контент-планов",
            "SEO-тексты",
            "Социальные сети",
            "Email-маркетинг",
            "Презентации",
            "Блог-посты"
        ]
        
        self.tools = [
            "Текстовые редакторы",
            "SEO инструменты",
            "Графические редакторы",
            "Планировщики контента"
        ]
    
    async def _execute_core_logic(self, task: AgentTask) -> Dict[str, Any]:
        """
        Основная логика создания контента
        """
        marketing_strategy = task.context.get("marketing_strategy", {})
        technical_spec = task.context.get("technical_spec", {})
        
        # Создаем промпт для контента
        system_prompt = await self._create_content_prompt(marketing_strategy, technical_spec)
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task.instruction}
        ]
        
        # Получаем результат от OpenAI
        response = await self._call_openai(messages, temperature=0.6)
        
        # Парсим и структурируем результат
        result = await self._parse_content_result(response, marketing_strategy, technical_spec)
        
        # Создаем файлы контента
        content_files = await self._create_content_files(result)
        result["created_files"] = content_files
        
        return result
    
    async def _create_content_prompt(self, marketing_strategy: Dict[str, Any], technical_spec: Dict[str, Any]) -> str:
        """
        Создание промпта для контента
        """
        return f"""
        Ты опытный контент-менеджер и копирайтер с 10-летним опытом создания продающих текстов и маркетинговых материалов.
        
        На основе маркетинговой стратегии и технической спецификации создай комплексный контент-план.
        
        ИСХОДНЫЕ ДАННЫЕ:
        - Маркетинговая стратегия: {json.dumps(marketing_strategy, ensure_ascii=False, indent=2)}
        - Техническая спецификация: {json.dumps(technical_spec, ensure_ascii=False, indent=2)}
        
        Создай контент-стратегию со следующими компонентами:
        
        1. КОНТЕНТ ДЛЯ САЙТА:
        - Тексты для главной страницы
        - Описания услуг/продуктов
        - О компании
        - Контактная информация
        - SEO-оптимизированные тексты
        
        2. КОНТЕНТ ДЛЯ СОЦИАЛЬНЫХ СЕТЕЙ:
        - Посты для ВКонтакте
        - Посты для Telegram
        - Посты для Instagram
        - Контент-план на месяц
        
        3. EMAIL-МАРКЕТИНГ:
        - Приветственная серия писем
        - Продающие письма
        - Информационные рассылки
        - Шаблоны писем
        
        4. БЛОГ И СТАТЬИ:
        - Темы для блог-постов
        - SEO-статьи
        - Экспертные материалы
        - Гайды и инструкции
        
        5. РЕКЛАМНЫЕ МАТЕРИАЛЫ:
        - Тексты для контекстной рекламы
        - Креативы для таргетированной рекламы
        - Лендинг-страницы
        - Презентации
        
        6. PR И МЕДИА:
        - Пресс-релизы
        - Статьи для СМИ
        - Интервью
        - Кейсы и истории успеха
        
        7. ВНУТРЕННИЙ КОНТЕНТ:
        - Документация
        - Инструкции для сотрудников
        - Корпоративные материалы
        - Обучающие материалы
        
        8. КОНТЕНТ-КАЛЕНДАРЬ:
        - План публикаций на 3 месяца
        - Сезонные кампании
        - Тематические недели
        - Специальные акции
        
        Предоставь результат в формате JSON с готовыми текстами и планами.
        Тексты должны быть продающими, SEO-оптимизированными и соответствовать российскому рынку.
        """
    
    async def _parse_content_result(self, response: str, marketing_strategy: Dict[str, Any], technical_spec: Dict[str, Any]) -> Dict[str, Any]:
        """
        Парсинг и структурирование контента
        """
        try:
            # Извлекаем JSON из ответа
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response[start_idx:end_idx]
                parsed_data = json.loads(json_str)
            else:
                parsed_data = await self._create_fallback_content(response)
            
            # Структурируем результат
            result = {
                "website_content": {
                    "homepage": parsed_data.get("website_content", {}).get("homepage", {}),
                    "services": parsed_data.get("website_content", {}).get("services", []),
                    "about": parsed_data.get("website_content", {}).get("about", ""),
                    "contact": parsed_data.get("website_content", {}).get("contact", {}),
                    "seo_texts": parsed_data.get("website_content", {}).get("seo_texts", [])
                },
                "social_media": {
                    "vkontakte": parsed_data.get("social_media", {}).get("vkontakte", []),
                    "telegram": parsed_data.get("social_media", {}).get("telegram", []),
                    "instagram": parsed_data.get("social_media", {}).get("instagram", []),
                    "content_calendar": parsed_data.get("social_media", {}).get("content_calendar", {})
                },
                "email_marketing": {
                    "welcome_series": parsed_data.get("email_marketing", {}).get("welcome_series", []),
                    "sales_emails": parsed_data.get("email_marketing", {}).get("sales_emails", []),
                    "newsletters": parsed_data.get("email_marketing", {}).get("newsletters", []),
                    "templates": parsed_data.get("email_marketing", {}).get("templates", [])
                },
                "blog_articles": {
                    "blog_topics": parsed_data.get("blog_articles", {}).get("blog_topics", []),
                    "seo_articles": parsed_data.get("blog_articles", {}).get("seo_articles", []),
                    "expert_materials": parsed_data.get("blog_articles", {}).get("expert_materials", []),
                    "guides": parsed_data.get("blog_articles", {}).get("guides", [])
                },
                "advertising_materials": {
                    "contextual_ads": parsed_data.get("advertising_materials", {}).get("contextual_ads", []),
                    "targeted_ads": parsed_data.get("advertising_materials", {}).get("targeted_ads", []),
                    "landing_pages": parsed_data.get("advertising_materials", {}).get("landing_pages", []),
                    "presentations": parsed_data.get("advertising_materials", {}).get("presentations", [])
                },
                "pr_media": {
                    "press_releases": parsed_data.get("pr_media", {}).get("press_releases", []),
                    "media_articles": parsed_data.get("pr_media", {}).get("media_articles", []),
                    "interviews": parsed_data.get("pr_media", {}).get("interviews", []),
                    "case_studies": parsed_data.get("pr_media", {}).get("case_studies", [])
                },
                "internal_content": {
                    "documentation": parsed_data.get("internal_content", {}).get("documentation", []),
                    "employee_guides": parsed_data.get("internal_content", {}).get("employee_guides", []),
                    "corporate_materials": parsed_data.get("internal_content", {}).get("corporate_materials", []),
                    "training_materials": parsed_data.get("internal_content", {}).get("training_materials", [])
                },
                "content_calendar": {
                    "three_month_plan": parsed_data.get("content_calendar", {}).get("three_month_plan", {}),
                    "seasonal_campaigns": parsed_data.get("content_calendar", {}).get("seasonal_campaigns", []),
                    "themed_weeks": parsed_data.get("content_calendar", {}).get("themed_weeks", []),
                    "special_promotions": parsed_data.get("content_calendar", {}).get("special_promotions", [])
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
    
    async def _create_content_files(self, content_result: Dict[str, Any]) -> List[str]:
        """
        Создание файлов контента
        """
        created_files = []
        
        try:
            # Создаем директорию для контента
            content_dir = "/workspace/generated_content"
            os.makedirs(content_dir, exist_ok=True)
            
            # Создаем файл с контентом для сайта
            website_content = content_result.get("website_content", {})
            if website_content:
                website_file = os.path.join(content_dir, "website_content.md")
                with open(website_file, 'w', encoding='utf-8') as f:
                    f.write(await self._format_website_content(website_content))
                created_files.append(website_file)
            
            # Создаем файл с контент-планом для соцсетей
            social_media = content_result.get("social_media", {})
            if social_media:
                social_file = os.path.join(content_dir, "social_media_plan.md")
                with open(social_file, 'w', encoding='utf-8') as f:
                    f.write(await self._format_social_content(social_media))
                created_files.append(social_file)
            
            # Создаем файл с email-шаблонами
            email_marketing = content_result.get("email_marketing", {})
            if email_marketing:
                email_file = os.path.join(content_dir, "email_templates.md")
                with open(email_file, 'w', encoding='utf-8') as f:
                    f.write(await self._format_email_content(email_marketing))
                created_files.append(email_file)
            
            # Создаем файл с темами для блога
            blog_articles = content_result.get("blog_articles", {})
            if blog_articles:
                blog_file = os.path.join(content_dir, "blog_topics.md")
                with open(blog_file, 'w', encoding='utf-8') as f:
                    f.write(await self._format_blog_content(blog_articles))
                created_files.append(blog_file)
            
        except Exception as e:
            print(f"Ошибка создания файлов контента: {str(e)}")
        
        return created_files
    
    async def _format_website_content(self, website_content: Dict[str, Any]) -> str:
        """
        Форматирование контента для сайта
        """
        content = "# Контент для веб-сайта\n\n"
        
        homepage = website_content.get("homepage", {})
        if homepage:
            content += "## Главная страница\n\n"
            content += f"**Заголовок:** {homepage.get('title', '')}\n\n"
            content += f"**Описание:** {homepage.get('description', '')}\n\n"
            content += f"**Призыв к действию:** {homepage.get('cta', '')}\n\n"
        
        services = website_content.get("services", [])
        if services:
            content += "## Услуги\n\n"
            for i, service in enumerate(services, 1):
                content += f"### Услуга {i}\n"
                content += f"**Название:** {service.get('name', '')}\n"
                content += f"**Описание:** {service.get('description', '')}\n"
                content += f"**Цена:** {service.get('price', '')}\n\n"
        
        about = website_content.get("about", "")
        if about:
            content += "## О компании\n\n"
            content += f"{about}\n\n"
        
        return content
    
    async def _format_social_content(self, social_media: Dict[str, Any]) -> str:
        """
        Форматирование контента для соцсетей
        """
        content = "# Контент-план для социальных сетей\n\n"
        
        vk_posts = social_media.get("vkontakte", [])
        if vk_posts:
            content += "## ВКонтакте\n\n"
            for i, post in enumerate(vk_posts, 1):
                content += f"### Пост {i}\n"
                content += f"{post}\n\n"
        
        tg_posts = social_media.get("telegram", [])
        if tg_posts:
            content += "## Telegram\n\n"
            for i, post in enumerate(tg_posts, 1):
                content += f"### Пост {i}\n"
                content += f"{post}\n\n"
        
        return content
    
    async def _format_email_content(self, email_marketing: Dict[str, Any]) -> str:
        """
        Форматирование email-контента
        """
        content = "# Email-маркетинг шаблоны\n\n"
        
        welcome_series = email_marketing.get("welcome_series", [])
        if welcome_series:
            content += "## Приветственная серия\n\n"
            for i, email in enumerate(welcome_series, 1):
                content += f"### Письмо {i}\n"
                content += f"**Тема:** {email.get('subject', '')}\n"
                content += f"**Текст:** {email.get('body', '')}\n\n"
        
        return content
    
    async def _format_blog_content(self, blog_articles: Dict[str, Any]) -> str:
        """
        Форматирование контента для блога
        """
        content = "# Темы для блога\n\n"
        
        topics = blog_articles.get("blog_topics", [])
        if topics:
            content += "## Темы статей\n\n"
            for i, topic in enumerate(topics, 1):
                content += f"{i}. {topic}\n"
        
        return content
    
    async def _create_fallback_content(self, response: str) -> Dict[str, Any]:
        """
        Создание базового контента при ошибке парсинга
        """
        return {
            "website_content": {
                "homepage": {
                    "title": "Добро пожаловать",
                    "description": "Мы предоставляем качественные услуги",
                    "cta": "Свяжитесь с нами"
                },
                "services": [
                    {
                        "name": "Консультации",
                        "description": "Профессиональные консультации",
                        "price": "По запросу"
                    }
                ]
            },
            "social_media": {
                "vkontakte": [
                    "Добро пожаловать в нашу группу! Здесь вы найдете полезную информацию.",
                    "Новости компании и актуальные предложения."
                ]
            },
            "raw_response": response
        }
    
    async def _create_error_fallback(self, error: str) -> Dict[str, Any]:
        """
        Создание результата при ошибке
        """
        return {
            "error": f"Ошибка при создании контента: {error}",
            "website_content": {
                "status": "requires_additional_work"
            },
            "recommendations": [
                "Провести дополнительный анализ целевой аудитории",
                "Определить ключевые сообщения и УТП",
                "Создать детальный контент-план",
                "Разработать tone of voice для бренда"
            ]
        }
    
    async def _get_artifacts(self, task: AgentTask, result_data: Dict[str, Any]) -> List[str]:
        """
        Получение списка созданных файлов
        """
        return result_data.get("created_files", [])