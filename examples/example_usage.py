"""Example usage of the agent orchestration system."""

import asyncio
from orchestrator import AgentOrchestrator


async def example_online_school():
    """Example: Create an online programming school."""
    
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    mission = {
        "goal": "Создать онлайн-школу по программированию для начинающих",
        "description": "Платформа с видео-курсами, практическими заданиями и менторской поддержкой",
        "target_audience": "Начинающие разработчики 18-35 лет, желающие сменить профессию",
        "budget": 50000,
        "timeline": "3 месяца",
        "requirements": {
            "languages": ["Python", "JavaScript"],
            "features": ["video courses", "code practice", "mentorship", "certificates"]
        }
    }
    
    result = await orchestrator.execute_mission(mission)
    
    print(f"\nMission ID: {result['mission_id']}")
    print(f"Status: {result['status']}")
    print(f"Execution time: {result['execution_time']:.2f} seconds")
    
    await orchestrator.close()
    
    return result


async def example_ecommerce():
    """Example: Create an e-commerce business."""
    
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    mission = {
        "goal": "Запустить интернет-магазин экологичных товаров для дома",
        "description": "Маркетплейс эко-продуктов с фокусом на устойчивое потребление",
        "target_audience": "Экологически осознанные покупатели 25-45 лет, средний доход",
        "budget": 100000,
        "timeline": "4 месяца",
        "requirements": {
            "categories": ["cleaning", "personal care", "home goods"],
            "features": ["online store", "subscription model", "blog", "eco-calculator"]
        }
    }
    
    result = await orchestrator.execute_mission(mission)
    
    print(f"\nMission ID: {result['mission_id']}")
    print(f"Status: {result['status']}")
    
    await orchestrator.close()
    
    return result


async def example_saas_product():
    """Example: Create a SaaS product."""
    
    orchestrator = AgentOrchestrator()
    await orchestrator.initialize()
    
    mission = {
        "goal": "Создать SaaS-платформу для управления контентом в соцсетях",
        "description": "Инструмент для планирования, создания и аналитики контента",
        "target_audience": "SMM-специалисты, маркетологи, малый бизнес",
        "budget": 75000,
        "timeline": "6 месяцев",
        "requirements": {
            "platforms": ["Instagram", "Facebook", "LinkedIn", "Twitter"],
            "features": [
                "content calendar",
                "AI content generation",
                "analytics dashboard",
                "team collaboration",
                "auto-posting"
            ]
        }
    }
    
    result = await orchestrator.execute_mission(mission)
    
    print(f"\nMission ID: {result['mission_id']}")
    print(f"Status: {result['status']}")
    
    await orchestrator.close()
    
    return result


if __name__ == "__main__":
    print("=" * 60)
    print("EXAMPLE 1: Online Programming School")
    print("=" * 60)
    asyncio.run(example_online_school())
    
    print("\n\n" + "=" * 60)
    print("EXAMPLE 2: E-commerce Eco-Store")
    print("=" * 60)
    # asyncio.run(example_ecommerce())
    
    print("\n\n" + "=" * 60)
    print("EXAMPLE 3: SaaS Social Media Tool")
    print("=" * 60)
    # asyncio.run(example_saas_product())
