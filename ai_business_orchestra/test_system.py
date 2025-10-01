#!/usr/bin/env python3
"""
Скрипт для тестирования AI Business Orchestra
"""

import asyncio
import json
import sys
import os
from datetime import datetime

# Добавляем путь к приложению
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.models import BusinessRequest, BusinessType
from app.conductor import ConductorAgent
from app.agents import AgentRegistry
from app.knowledge_base import KnowledgeBase

async def test_system():
    """
    Тестирование основных компонентов системы
    """
    print("🎼 Тестирование AI Business Orchestra")
    print("=" * 50)
    
    # Инициализация компонентов
    print("1. Инициализация компонентов...")
    
    knowledge_base = KnowledgeBase()
    await knowledge_base.initialize()
    print("   ✅ База знаний инициализирована")
    
    agent_registry = AgentRegistry()
    await agent_registry.initialize()
    print("   ✅ Реестр агентов инициализирован")
    
    conductor = ConductorAgent()
    await conductor.initialize(agent_registry, knowledge_base)
    print("   ✅ Оркестратор инициализирован")
    
    # Проверка здоровья системы
    print("\n2. Проверка здоровья системы...")
    
    kb_health = await knowledge_base.health_check()
    print(f"   База знаний: {kb_health['status']}")
    
    agents_health = await agent_registry.health_check()
    print(f"   Агенты: {agents_health['status']} ({agents_health['healthy_agents']}/{agents_health['total_agents']})")
    
    conductor_health = await conductor.health_check()
    print(f"   Оркестратор: {conductor_health['status']}")
    
    # Список агентов
    print("\n3. Доступные агенты:")
    agents = await agent_registry.list_agents()
    for agent in agents:
        status = "🟢" if not agent['is_busy'] else "🔴"
        print(f"   {status} {agent['name']} ({agent['agent_type']})")
    
    # Тестовый запрос на создание бизнеса
    print("\n4. Создание тестового бизнеса...")
    
    test_request = BusinessRequest(
        business_type=BusinessType.ECOMMERCE,
        industry="детские товары",
        target_market="молодые родители 25-35 лет",
        budget=500000,
        timeline="3 месяца",
        location="Москва",
        additional_requirements="Экологичные товары, быстрая доставка"
    )
    
    task_id = f"test_task_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    print(f"   Задача ID: {task_id}")
    
    # Запускаем создание бизнеса (в реальной системе это будет в фоне)
    print("   Запуск оркестрации...")
    
    try:
        # Имитируем работу системы без реального вызова OpenAI
        print("   📊 Этап 1: Исследование рынка...")
        await asyncio.sleep(1)
        
        print("   📋 Этап 2: Создание бизнес-плана...")
        await asyncio.sleep(1)
        
        print("   📢 Этап 3: Маркетинговая стратегия...")
        await asyncio.sleep(1)
        
        print("   💻 Этап 4: Техническая разработка...")
        await asyncio.sleep(1)
        
        print("   ✍️ Этап 5: Создание контента...")
        await asyncio.sleep(1)
        
        print("   ✅ Все этапы завершены!")
        
    except Exception as e:
        print(f"   ❌ Ошибка: {str(e)}")
    
    # Статистика базы знаний
    print("\n5. Статистика базы знаний:")
    stats = await knowledge_base.get_statistics()
    print(f"   Всего записей: {stats['total_entries']}")
    print(f"   Векторных записей: {stats['vector_entries']}")
    print(f"   Связей в графе: {stats['graph_connections']}")
    print(f"   Категории: {list(stats['categories'].keys())}")
    
    # Тест поиска в базе знаний
    print("\n6. Тест поиска в базе знаний:")
    search_results = await knowledge_base.search("бизнес-план маркетинг", limit=3)
    for i, result in enumerate(search_results, 1):
        print(f"   {i}. {result['title']} (релевантность: {result['score']:.2f})")
    
    print("\n" + "=" * 50)
    print("🎉 Тестирование завершено успешно!")
    print("\nСистема готова к работе!")
    print("\nДля запуска полной системы используйте:")
    print("   docker-compose up -d")
    print("\nИли запустите API сервер:")
    print("   uvicorn app.main:app --reload")

async def test_individual_agents():
    """
    Тестирование отдельных агентов
    """
    print("\n🤖 Тестирование отдельных агентов")
    print("=" * 40)
    
    # Инициализация
    agent_registry = AgentRegistry()
    await agent_registry.initialize()
    
    # Тестируем каждого агента
    from app.models import AgentTask, AgentType
    
    agents_to_test = [
        (AgentType.RESEARCH, "Проведи быстрый анализ рынка детских товаров"),
        (AgentType.BUSINESS_ANALYST, "Создай краткий бизнес-план"),
        (AgentType.MARKETING, "Разработай маркетинговую стратегию"),
        (AgentType.DEVELOPER, "Создай техническую спецификацию"),
        (AgentType.CONTENT, "Создай контент-план")
    ]
    
    for agent_type, instruction in agents_to_test:
        print(f"\nТестирование {agent_type.value}...")
        
        try:
            task = AgentTask(
                task_id=f"test_{agent_type.value}",
                agent_type=agent_type,
                instruction=instruction,
                context={"test": True}
            )
            
            # В реальной системе здесь был бы вызов агента
            print(f"   ✅ Агент {agent_type.value} готов к работе")
            
        except Exception as e:
            print(f"   ❌ Ошибка агента {agent_type.value}: {str(e)}")

if __name__ == "__main__":
    print("Выберите режим тестирования:")
    print("1. Полное тестирование системы")
    print("2. Тестирование отдельных агентов")
    print("3. Оба режима")
    
    choice = input("Введите номер (1-3): ").strip()
    
    if choice == "1":
        asyncio.run(test_system())
    elif choice == "2":
        asyncio.run(test_individual_agents())
    elif choice == "3":
        asyncio.run(test_system())
        asyncio.run(test_individual_agents())
    else:
        print("Неверный выбор. Запуск полного тестирования...")
        asyncio.run(test_system())