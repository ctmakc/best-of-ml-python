"""
Агент разработчика для создания технических решений
"""

import json
import os
from typing import Dict, Any, List
from .base_agent import BaseAgent
from ..models import AgentTask, AgentType

class DeveloperAgent(BaseAgent):
    """
    Агент для создания технических решений, веб-сайтов и архитектуры
    """
    
    def __init__(self):
        super().__init__(
            agent_id="developer_001",
            agent_type=AgentType.DEVELOPER,
            name="Разработчик",
            description="Специалист по веб-разработке, архитектуре и техническим решениям"
        )
        
        self.capabilities = [
            "Веб-разработка",
            "Техническая архитектура",
            "Frontend разработка",
            "Backend разработка",
            "Базы данных",
            "API интеграции",
            "DevOps"
        ]
        
        self.tools = [
            "HTML/CSS/JavaScript",
            "React/Vue.js",
            "Python/Node.js",
            "PostgreSQL/MongoDB",
            "Docker",
            "AWS/Yandex Cloud"
        ]
    
    async def _execute_core_logic(self, task: AgentTask) -> Dict[str, Any]:
        """
        Основная логика создания технических решений
        """
        business_plan = task.context.get("business_plan", {})
        marketing_strategy = task.context.get("marketing_strategy", {})
        
        # Создаем промпт для технических решений
        system_prompt = await self._create_technical_prompt(business_plan, marketing_strategy)
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": task.instruction}
        ]
        
        # Получаем результат от OpenAI
        response = await self._call_openai(messages, temperature=0.3)
        
        # Парсим и структурируем результат
        result = await self._parse_technical_spec(response, business_plan, marketing_strategy)
        
        # Создаем базовый веб-сайт
        website_files = await self._create_website_files(result, business_plan, marketing_strategy)
        result["created_files"] = website_files
        
        return result
    
    async def _create_technical_prompt(self, business_plan: Dict[str, Any], marketing_strategy: Dict[str, Any]) -> str:
        """
        Создание промпта для технических решений
        """
        return f"""
        Ты ведущий технический архитектор с 15-летним опытом в веб-разработке и создании масштабируемых решений.
        
        На основе бизнес-плана и маркетинговой стратегии создай техническую архитектуру и спецификацию.
        
        ИСХОДНЫЕ ДАННЫЕ:
        - Бизнес-план: {json.dumps(business_plan, ensure_ascii=False, indent=2)}
        - Маркетинговая стратегия: {json.dumps(marketing_strategy, ensure_ascii=False, indent=2)}
        
        Создай техническую спецификацию со следующими компонентами:
        
        1. АРХИТЕКТУРА СИСТЕМЫ:
        - Общая архитектура решения
        - Компоненты системы
        - Взаимодействие между компонентами
        - Схема данных
        
        2. ТЕХНОЛОГИЧЕСКИЙ СТЕК:
        - Frontend технологии
        - Backend технологии
        - База данных
        - Инфраструктура и хостинг
        - Инструменты разработки
        
        3. ФУНКЦИОНАЛЬНЫЕ ТРЕБОВАНИЯ:
        - Основные функции системы
        - Пользовательские сценарии
        - API спецификация
        - Интеграции с внешними сервисами
        
        4. НЕФУНКЦИОНАЛЬНЫЕ ТРЕБОВАНИЯ:
        - Производительность
        - Масштабируемость
        - Безопасность
        - Доступность
        - Совместимость
        
        5. ВЕБЛАЙТ СПЕЦИФИКАЦИЯ:
        - Структура сайта
        - Дизайн и UX
        - Контент и функционал страниц
        - SEO требования
        - Мобильная адаптация
        
        6. БЕЗОПАСНОСТЬ:
        - Аутентификация и авторизация
        - Защита данных
        - HTTPS и SSL
        - Резервное копирование
        - Мониторинг безопасности
        
        7. ПЛАН РАЗРАБОТКИ:
        - Этапы разработки
        - Временные рамки
        - Ресурсы и команда
        - Тестирование и запуск
        
        8. ТЕХНИЧЕСКОЕ ОБСЛУЖИВАНИЕ:
        - Мониторинг системы
        - Обновления и патчи
        - Резервное копирование
        - Техническая поддержка
        
        Предоставь результат в формате JSON с детальными техническими решениями.
        Учитывай современные best practices и российские требования к веб-сайтам.
        """
    
    async def _parse_technical_spec(self, response: str, business_plan: Dict[str, Any], marketing_strategy: Dict[str, Any]) -> Dict[str, Any]:
        """
        Парсинг и структурирование технической спецификации
        """
        try:
            # Извлекаем JSON из ответа
            start_idx = response.find('{')
            end_idx = response.rfind('}') + 1
            
            if start_idx != -1 and end_idx != -1:
                json_str = response[start_idx:end_idx]
                parsed_data = json.loads(json_str)
            else:
                parsed_data = await self._create_fallback_spec(response)
            
            # Структурируем результат
            result = {
                "system_architecture": {
                    "overview": parsed_data.get("system_architecture", {}).get("overview", ""),
                    "components": parsed_data.get("system_architecture", {}).get("components", []),
                    "interactions": parsed_data.get("system_architecture", {}).get("interactions", []),
                    "data_schema": parsed_data.get("system_architecture", {}).get("data_schema", {})
                },
                "technology_stack": {
                    "frontend": parsed_data.get("technology_stack", {}).get("frontend", []),
                    "backend": parsed_data.get("technology_stack", {}).get("backend", []),
                    "database": parsed_data.get("technology_stack", {}).get("database", []),
                    "infrastructure": parsed_data.get("technology_stack", {}).get("infrastructure", []),
                    "development_tools": parsed_data.get("technology_stack", {}).get("development_tools", [])
                },
                "functional_requirements": {
                    "core_features": parsed_data.get("functional_requirements", {}).get("core_features", []),
                    "user_scenarios": parsed_data.get("functional_requirements", {}).get("user_scenarios", []),
                    "api_specification": parsed_data.get("functional_requirements", {}).get("api_specification", {}),
                    "integrations": parsed_data.get("functional_requirements", {}).get("integrations", [])
                },
                "non_functional_requirements": {
                    "performance": parsed_data.get("non_functional_requirements", {}).get("performance", {}),
                    "scalability": parsed_data.get("non_functional_requirements", {}).get("scalability", {}),
                    "security": parsed_data.get("non_functional_requirements", {}).get("security", {}),
                    "availability": parsed_data.get("non_functional_requirements", {}).get("availability", {}),
                    "compatibility": parsed_data.get("non_functional_requirements", {}).get("compatibility", [])
                },
                "website_specification": {
                    "site_structure": parsed_data.get("website_specification", {}).get("site_structure", []),
                    "design_ux": parsed_data.get("website_specification", {}).get("design_ux", {}),
                    "page_content": parsed_data.get("website_specification", {}).get("page_content", {}),
                    "seo_requirements": parsed_data.get("website_specification", {}).get("seo_requirements", []),
                    "mobile_adaptation": parsed_data.get("website_specification", {}).get("mobile_adaptation", {})
                },
                "security": {
                    "authentication": parsed_data.get("security", {}).get("authentication", {}),
                    "data_protection": parsed_data.get("security", {}).get("data_protection", []),
                    "ssl_https": parsed_data.get("security", {}).get("ssl_https", {}),
                    "backup_strategy": parsed_data.get("security", {}).get("backup_strategy", {}),
                    "monitoring": parsed_data.get("security", {}).get("monitoring", [])
                },
                "development_plan": {
                    "phases": parsed_data.get("development_plan", {}).get("phases", []),
                    "timeline": parsed_data.get("development_plan", {}).get("timeline", {}),
                    "resources": parsed_data.get("development_plan", {}).get("resources", {}),
                    "testing_deployment": parsed_data.get("development_plan", {}).get("testing_deployment", {})
                },
                "maintenance": {
                    "monitoring": parsed_data.get("maintenance", {}).get("monitoring", []),
                    "updates": parsed_data.get("maintenance", {}).get("updates", {}),
                    "backup": parsed_data.get("maintenance", {}).get("backup", {}),
                    "support": parsed_data.get("maintenance", {}).get("support", {})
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
            return await self._create_error_fallback(str(e))
    
    async def _create_website_files(self, tech_spec: Dict[str, Any], business_plan: Dict[str, Any], marketing_strategy: Dict[str, Any]) -> List[str]:
        """
        Создание файлов веб-сайта
        """
        created_files = []
        
        try:
            # Создаем директорию для сайта
            website_dir = "/workspace/generated_website"
            os.makedirs(website_dir, exist_ok=True)
            
            # Получаем данные для сайта
            business_name = business_plan.get("business_description", {}).get("mission", "Новый бизнес")
            uvp = marketing_strategy.get("positioning_branding", {}).get("unique_value_proposition", "Уникальное предложение")
            
            # Создаем HTML файл
            html_content = await self._generate_html(business_name, uvp, tech_spec)
            html_file = os.path.join(website_dir, "index.html")
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            created_files.append(html_file)
            
            # Создаем CSS файл
            css_content = await self._generate_css()
            css_file = os.path.join(website_dir, "styles.css")
            with open(css_file, 'w', encoding='utf-8') as f:
                f.write(css_content)
            created_files.append(css_file)
            
            # Создаем JavaScript файл
            js_content = await self._generate_js()
            js_file = os.path.join(website_dir, "script.js")
            with open(js_file, 'w', encoding='utf-8') as f:
                f.write(js_content)
            created_files.append(js_file)
            
        except Exception as e:
            print(f"Ошибка создания файлов сайта: {str(e)}")
        
        return created_files
    
    async def _generate_html(self, business_name: str, uvp: str, tech_spec: Dict[str, Any]) -> str:
        """
        Генерация HTML кода
        """
        return f"""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{business_name}</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>
    <header>
        <nav>
            <div class="logo">
                <h1>{business_name}</h1>
            </div>
            <ul class="nav-menu">
                <li><a href="#home">Главная</a></li>
                <li><a href="#about">О нас</a></li>
                <li><a href="#services">Услуги</a></li>
                <li><a href="#contact">Контакты</a></li>
            </ul>
        </nav>
    </header>

    <main>
        <section id="home" class="hero">
            <div class="hero-content">
                <h2>{uvp}</h2>
                <p>Добро пожаловать в {business_name} - ваш надежный партнер в достижении целей.</p>
                <button class="cta-button">Узнать больше</button>
            </div>
        </section>

        <section id="about" class="about">
            <div class="container">
                <h2>О нашей компании</h2>
                <p>Мы предоставляем качественные услуги и продукты, которые помогают нашим клиентам достигать успеха.</p>
            </div>
        </section>

        <section id="services" class="services">
            <div class="container">
                <h2>Наши услуги</h2>
                <div class="services-grid">
                    <div class="service-card">
                        <h3>Консультации</h3>
                        <p>Профессиональные консультации от экспертов</p>
                    </div>
                    <div class="service-card">
                        <h3>Решения</h3>
                        <p>Индивидуальные решения для вашего бизнеса</p>
                    </div>
                    <div class="service-card">
                        <h3>Поддержка</h3>
                        <p>Круглосуточная техническая поддержка</p>
                    </div>
                </div>
            </div>
        </section>

        <section id="contact" class="contact">
            <div class="container">
                <h2>Свяжитесь с нами</h2>
                <form class="contact-form">
                    <input type="text" placeholder="Ваше имя" required>
                    <input type="email" placeholder="Email" required>
                    <textarea placeholder="Сообщение" required></textarea>
                    <button type="submit">Отправить</button>
                </form>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <p>&copy; 2024 {business_name}. Все права защищены.</p>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>"""
    
    async def _generate_css(self) -> str:
        """
        Генерация CSS стилей
        """
        return """/* Общие стили */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Arial', sans-serif;
    line-height: 1.6;
    color: #333;
}

.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* Заголовок */
header {
    background: #fff;
    box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    position: fixed;
    width: 100%;
    top: 0;
    z-index: 1000;
}

nav {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 2rem;
}

.logo h1 {
    color: #2c3e50;
    font-size: 1.8rem;
}

.nav-menu {
    display: flex;
    list-style: none;
    gap: 2rem;
}

.nav-menu a {
    text-decoration: none;
    color: #333;
    font-weight: 500;
    transition: color 0.3s;
}

.nav-menu a:hover {
    color: #3498db;
}

/* Главная секция */
.hero {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 150px 0 100px;
    text-align: center;
}

.hero-content h2 {
    font-size: 3rem;
    margin-bottom: 1rem;
}

.hero-content p {
    font-size: 1.2rem;
    margin-bottom: 2rem;
    max-width: 600px;
    margin-left: auto;
    margin-right: auto;
}

.cta-button {
    background: #e74c3c;
    color: white;
    padding: 15px 30px;
    border: none;
    border-radius: 5px;
    font-size: 1.1rem;
    cursor: pointer;
    transition: background 0.3s;
}

.cta-button:hover {
    background: #c0392b;
}

/* Секции */
section {
    padding: 80px 0;
}

.about {
    background: #f8f9fa;
}

.about h2, .services h2, .contact h2 {
    text-align: center;
    margin-bottom: 3rem;
    font-size: 2.5rem;
    color: #2c3e50;
}

.about p {
    text-align: center;
    font-size: 1.1rem;
    max-width: 800px;
    margin: 0 auto;
}

/* Услуги */
.services-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
    margin-top: 3rem;
}

.service-card {
    background: white;
    padding: 2rem;
    border-radius: 10px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    text-align: center;
    transition: transform 0.3s;
}

.service-card:hover {
    transform: translateY(-5px);
}

.service-card h3 {
    color: #2c3e50;
    margin-bottom: 1rem;
    font-size: 1.5rem;
}

/* Контакты */
.contact {
    background: #f8f9fa;
}

.contact-form {
    max-width: 600px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}

.contact-form input,
.contact-form textarea {
    padding: 15px;
    border: 1px solid #ddd;
    border-radius: 5px;
    font-size: 1rem;
}

.contact-form textarea {
    height: 120px;
    resize: vertical;
}

.contact-form button {
    background: #3498db;
    color: white;
    padding: 15px;
    border: none;
    border-radius: 5px;
    font-size: 1.1rem;
    cursor: pointer;
    transition: background 0.3s;
}

.contact-form button:hover {
    background: #2980b9;
}

/* Подвал */
footer {
    background: #2c3e50;
    color: white;
    text-align: center;
    padding: 2rem 0;
}

/* Адаптивность */
@media (max-width: 768px) {
    .nav-menu {
        flex-direction: column;
        gap: 1rem;
    }
    
    .hero-content h2 {
        font-size: 2rem;
    }
    
    .services-grid {
        grid-template-columns: 1fr;
    }
}"""
    
    async def _generate_js(self) -> str:
        """
        Генерация JavaScript кода
        """
        return """// Плавная прокрутка для навигации
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Обработка формы контактов
document.querySelector('.contact-form').addEventListener('submit', function(e) {
    e.preventDefault();
    
    // Получаем данные формы
    const formData = new FormData(this);
    const name = this.querySelector('input[type="text"]').value;
    const email = this.querySelector('input[type="email"]').value;
    const message = this.querySelector('textarea').value;
    
    // Простая валидация
    if (!name || !email || !message) {
        alert('Пожалуйста, заполните все поля');
        return;
    }
    
    // Имитация отправки
    alert('Спасибо за ваше сообщение! Мы свяжемся с вами в ближайшее время.');
    this.reset();
});

// Анимация появления элементов при прокрутке
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Применяем анимацию к карточкам услуг
document.querySelectorAll('.service-card').forEach(card => {
    card.style.opacity = '0';
    card.style.transform = 'translateY(20px)';
    card.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(card);
});

// Активное меню при прокрутке
window.addEventListener('scroll', () => {
    const sections = document.querySelectorAll('section');
    const navLinks = document.querySelectorAll('.nav-menu a');
    
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        if (scrollY >= (sectionTop - 200)) {
            current = section.getAttribute('id');
        }
    });
    
    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active');
        }
    });
});"""
    
    async def _create_fallback_spec(self, response: str) -> Dict[str, Any]:
        """
        Создание базовой спецификации при ошибке парсинга
        """
        return {
            "technology_stack": {
                "frontend": ["HTML5", "CSS3", "JavaScript", "React"],
                "backend": ["Python", "FastAPI", "PostgreSQL"],
                "infrastructure": ["Docker", "Nginx", "Yandex Cloud"]
            },
            "website_specification": {
                "site_structure": ["Главная", "О нас", "Услуги", "Контакты"],
                "design_ux": {"style": "Современный", "colors": ["#3498db", "#2c3e50"]},
                "mobile_adaptation": {"responsive": True}
            },
            "raw_response": response
        }
    
    async def _create_error_fallback(self, error: str) -> Dict[str, Any]:
        """
        Создание результата при ошибке
        """
        return {
            "error": f"Ошибка при создании технической спецификации: {error}",
            "system_architecture": {
                "status": "requires_additional_work"
            },
            "recommendations": [
                "Провести дополнительный анализ технических требований",
                "Определить оптимальный технологический стек",
                "Создать детальную архитектуру системы",
                "Разработать план тестирования и развертывания"
            ]
        }
    
    async def _get_artifacts(self, task: AgentTask, result_data: Dict[str, Any]) -> List[str]:
        """
        Получение списка созданных файлов
        """
        return result_data.get("created_files", [])