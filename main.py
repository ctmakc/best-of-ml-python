"""Main entry point for the agent orchestration system."""

import asyncio
from datetime import datetime
from loguru import logger
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table

from orchestrator import AgentOrchestrator
from config.settings import settings


console = Console()


async def main():
    """Main function to run the orchestrator."""
    
    # Display welcome banner
    console.print("\n")
    console.print(Panel.fit(
        "[bold cyan]Multi-Agent Business Orchestration System[/bold cyan]\n"
        "[yellow]Координация AI-агентов для создания бизнеса[/yellow]",
        border_style="cyan"
    ))
    console.print("\n")
    
    # Initialize orchestrator
    console.print("[bold green]→[/bold green] Инициализация оркестратора...")
    orchestrator = AgentOrchestrator()
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Загрузка агентов и базы знаний...", total=None)
        await orchestrator.initialize()
        progress.update(task, completed=True)
    
    console.print("[bold green]✓[/bold green] Система готова!\n")
    
    # Display available agents
    agents_table = Table(title="Доступные агенты", show_header=True, header_style="bold magenta")
    agents_table.add_column("Агент", style="cyan")
    agents_table.add_column("Роль", style="yellow")
    agents_table.add_column("Специализация", style="green")
    
    agents_info = [
        ("Research Specialist", "Исследования", "Анализ рынка, конкуренты, тренды"),
        ("Business Planner", "Бизнес-план", "Финансовая модель, стратегия"),
        ("Marketing Strategist", "Маркетинг", "Стратегия продвижения, кампании"),
        ("Full-Stack Developer", "Разработка", "Сайты, MVP, архитектура"),
        ("Data Analyst", "Аналитика", "KPI, метрики, дашборды"),
    ]
    
    for agent_name, role, specialization in agents_info:
        agents_table.add_row(agent_name, role, specialization)
    
    console.print(agents_table)
    console.print("\n")
    
    # Example mission
    console.print("[bold yellow]Пример миссии:[/bold yellow]\n")
    
    example_mission = {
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
    
    console.print(f"[cyan]Цель:[/cyan] {example_mission['goal']}")
    console.print(f"[cyan]Аудитория:[/cyan] {example_mission['target_audience']}")
    console.print(f"[cyan]Бюджет:[/cyan] ${example_mission['budget']:,}")
    console.print(f"[cyan]Срок:[/cyan] {example_mission['timeline']}\n")
    
    # Ask user if they want to run the example
    console.print("[bold]Запустить пример миссии? (y/n):[/bold] ", end="")
    
    # For demo purposes, we'll auto-run
    console.print("y\n")
    
    # Execute mission
    console.print("[bold green]→[/bold green] Запуск миссии...\n")
    
    try:
        result = await orchestrator.execute_mission(example_mission)
        
        # Display results
        console.print("\n")
        console.print(Panel.fit(
            f"[bold green]✓ Миссия завершена![/bold green]\n\n"
            f"[cyan]ID миссии:[/cyan] {result['mission_id']}\n"
            f"[cyan]Статус:[/cyan] {result['status']}\n"
            f"[cyan]Время выполнения:[/cyan] {result['execution_time']:.2f} сек",
            border_style="green"
        ))
        
        # Display stage summary
        console.print("\n[bold]Выполненные этапы:[/bold]\n")
        
        stages_table = Table(show_header=True, header_style="bold blue")
        stages_table.add_column("Этап", style="cyan")
        stages_table.add_column("Агенты", style="yellow")
        stages_table.add_column("Статус", style="green")
        
        stage_info = [
            ("1. Исследование рынка", "Research Agent", "✓ Завершено"),
            ("2. Бизнес-план", "Business Planner", "✓ Завершено"),
            ("3. Стратегии (параллельно)", "Marketing, Analytics, Developer", "✓ Завершено"),
            ("4. План реализации", "Business Planner (интеграция)", "✓ Завершено"),
        ]
        
        for stage, agents, status in stage_info:
            stages_table.add_row(stage, agents, status)
        
        console.print(stages_table)
        
        # Knowledge base stats
        console.print("\n[bold]Статистика базы знаний:[/bold]")
        kb_stats = await orchestrator.get_knowledge_stats()
        console.print(f"  Документов в базе: {kb_stats.get('total_documents', 0)}")
        
        console.print("\n[bold green]→[/bold green] Результаты сохранены в базе знаний")
        console.print("[bold green]→[/bold green] API сервер доступен на: http://localhost:8000")
        console.print("[bold green]→[/bold green] Документация API: http://localhost:8000/docs\n")
        
    except Exception as e:
        console.print(f"\n[bold red]✗ Ошибка:[/bold red] {e}\n")
        logger.exception("Mission failed")
    
    finally:
        # Cleanup
        await orchestrator.close()
        console.print("[dim]Система остановлена[/dim]\n")


if __name__ == "__main__":
    # Configure logging
    logger.add(
        settings.log_file,
        rotation="10 MB",
        level=settings.log_level
    )
    
    # Run main function
    asyncio.run(main())
