"""
Система базы знаний для AI Business Orchestra
"""

import asyncio
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
import hashlib

# Имитация векторной базы данных (в реальной системе используйте Pinecone/Weaviate)
from dataclasses import dataclass, field

from .models import (
    KnowledgeEntry, BusinessResult, AgentResult, AgentType,
    BusinessRequest, TaskStatusEnum
)

logger = logging.getLogger(__name__)

@dataclass
class VectorEntry:
    """Запись в векторной базе данных"""
    id: str
    content: str
    embedding: List[float] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)

class KnowledgeBase:
    """
    Система управления базой знаний с поддержкой векторного поиска
    """
    
    def __init__(self):
        # В реальной системе это будут подключения к базам данных
        self.vector_store: Dict[str, VectorEntry] = {}
        self.document_store: Dict[str, Dict[str, Any]] = {}
        self.graph_store: Dict[str, List[str]] = {}  # Простой граф связей
        self.business_results: Dict[str, BusinessResult] = {}
        self.agent_results: Dict[str, List[AgentResult]] = {}
        
        self.is_initialized = False
    
    async def initialize(self):
        """
        Инициализация базы знаний
        """
        if self.is_initialized:
            return
        
        # Загружаем базовые знания
        await self._load_base_knowledge()
        
        self.is_initialized = True
        logger.info("База знаний инициализирована")
    
    async def _load_base_knowledge(self):
        """
        Загрузка базовых знаний о бизнесе и маркетинге
        """
        base_knowledge = [
            {
                "id": "business_basics_001",
                "title": "Основы бизнес-планирования",
                "content": "Бизнес-план должен включать анализ рынка, финансовые прогнозы, маркетинговую стратегию и операционный план.",
                "category": "business_planning",
                "tags": ["бизнес-план", "планирование", "стратегия"],
                "source": "internal_knowledge"
            },
            {
                "id": "marketing_basics_001",
                "title": "Основы digital-маркетинга",
                "content": "Digital-маркетинг включает SEO, контекстную рекламу, социальные сети, email-маркетинг и контент-маркетинг.",
                "category": "marketing",
                "tags": ["digital-маркетинг", "SEO", "реклама"],
                "source": "internal_knowledge"
            },
            {
                "id": "tech_basics_001",
                "title": "Современные веб-технологии",
                "content": "Для создания современных веб-приложений используются React, Vue.js, Python, Node.js, PostgreSQL, MongoDB.",
                "category": "technology",
                "tags": ["веб-разработка", "технологии", "фреймворки"],
                "source": "internal_knowledge"
            },
            {
                "id": "content_basics_001",
                "title": "Принципы создания контента",
                "content": "Эффективный контент должен быть полезным, релевантным, SEO-оптимизированным и соответствовать потребностям аудитории.",
                "category": "content",
                "tags": ["контент", "копирайтинг", "SEO"],
                "source": "internal_knowledge"
            }
        ]
        
        for knowledge in base_knowledge:
            await self.store_knowledge_entry(KnowledgeEntry(
                id=knowledge["id"],
                title=knowledge["title"],
                content=knowledge["content"],
                category=knowledge["category"],
                tags=knowledge["tags"],
                source=knowledge["source"],
                created_at=datetime.now(),
                updated_at=datetime.now()
            ))
    
    async def store_knowledge_entry(self, entry: KnowledgeEntry):
        """
        Сохранение записи в базе знаний
        """
        # Сохраняем в документное хранилище
        self.document_store[entry.id] = entry.dict()
        
        # Создаем векторное представление (в реальной системе используйте embeddings)
        vector_entry = VectorEntry(
            id=entry.id,
            content=entry.content,
            embedding=await self._create_mock_embedding(entry.content),
            metadata={
                "title": entry.title,
                "category": entry.category,
                "tags": entry.tags,
                "source": entry.source,
                "confidence": entry.confidence
            }
        )
        self.vector_store[entry.id] = vector_entry
        
        # Обновляем граф связей
        await self._update_graph_connections(entry)
        
        logger.info(f"Сохранена запись в базе знаний: {entry.title}")
    
    async def _create_mock_embedding(self, text: str) -> List[float]:
        """
        Создание mock embedding'а (в реальной системе используйте OpenAI embeddings)
        """
        # Простая имитация векторного представления
        import random
        random.seed(hash(text) % 2**32)
        return [random.random() for _ in range(384)]
    
    async def _update_graph_connections(self, entry: KnowledgeEntry):
        """
        Обновление связей в графе знаний
        """
        # Простая логика связывания по тегам и категориям
        connections = []
        
        for existing_id, existing_entry in self.document_store.items():
            if existing_id == entry.id:
                continue
            
            # Связываем по категориям
            if existing_entry.get("category") == entry.category:
                connections.append(existing_id)
            
            # Связываем по общим тегам
            common_tags = set(existing_entry.get("tags", [])) & set(entry.tags)
            if common_tags:
                connections.append(existing_id)
        
        self.graph_store[entry.id] = connections
    
    async def search(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Поиск в базе знаний
        """
        # Создаем embedding для запроса
        query_embedding = await self._create_mock_embedding(query)
        
        # Вычисляем similarity (косинусное сходство)
        results = []
        for entry_id, vector_entry in self.vector_store.items():
            similarity = await self._calculate_similarity(query_embedding, vector_entry.embedding)
            
            # Также проверяем текстовое совпадение
            text_score = await self._calculate_text_similarity(query, vector_entry.content)
            
            # Комбинированный скор
            combined_score = similarity * 0.7 + text_score * 0.3
            
            if combined_score > 0.1:  # Порог релевантности
                doc_entry = self.document_store[entry_id]
                results.append({
                    "id": entry_id,
                    "title": doc_entry.get("title", ""),
                    "content": doc_entry.get("content", ""),
                    "category": doc_entry.get("category", ""),
                    "tags": doc_entry.get("tags", []),
                    "score": combined_score,
                    "metadata": vector_entry.metadata
                })
        
        # Сортируем по релевантности
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]
    
    async def _calculate_similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Вычисление косинусного сходства
        """
        if len(embedding1) != len(embedding2):
            return 0.0
        
        dot_product = sum(a * b for a, b in zip(embedding1, embedding2))
        norm1 = sum(a * a for a in embedding1) ** 0.5
        norm2 = sum(b * b for b in embedding2) ** 0.5
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return dot_product / (norm1 * norm2)
    
    async def _calculate_text_similarity(self, query: str, content: str) -> float:
        """
        Простое текстовое сходство
        """
        query_words = set(query.lower().split())
        content_words = set(content.lower().split())
        
        if not query_words or not content_words:
            return 0.0
        
        intersection = query_words & content_words
        union = query_words | content_words
        
        return len(intersection) / len(union)
    
    async def store_business_result(self, result: BusinessResult):
        """
        Сохранение результата создания бизнеса
        """
        self.business_results[result.task_id] = result
        
        # Создаем записи в базе знаний из результата
        await self._extract_knowledge_from_business_result(result)
        
        logger.info(f"Сохранен результат бизнеса: {result.task_id}")
    
    async def _extract_knowledge_from_business_result(self, result: BusinessResult):
        """
        Извлечение знаний из результата создания бизнеса
        """
        # Извлекаем знания из исследования рынка
        if result.market_research:
            await self._extract_market_research_knowledge(result.task_id, result.market_research)
        
        # Извлекаем знания из бизнес-плана
        if result.business_plan:
            await self._extract_business_plan_knowledge(result.task_id, result.business_plan)
        
        # Извлекаем знания из маркетинговой стратегии
        if result.marketing_strategy:
            await self._extract_marketing_knowledge(result.task_id, result.marketing_strategy)
    
    async def _extract_market_research_knowledge(self, task_id: str, market_research: Dict[str, Any]):
        """
        Извлечение знаний из исследования рынка
        """
        # Создаем запись о размере рынка
        if "market_size" in market_research:
            entry = KnowledgeEntry(
                id=f"market_size_{task_id}",
                title=f"Размер рынка - {task_id}",
                content=json.dumps(market_research["market_size"], ensure_ascii=False),
                category="market_analysis",
                tags=["размер рынка", "анализ", task_id],
                source=f"business_result_{task_id}",
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            await self.store_knowledge_entry(entry)
        
        # Создаем записи о конкурентах
        if "competitors" in market_research:
            entry = KnowledgeEntry(
                id=f"competitors_{task_id}",
                title=f"Анализ конкурентов - {task_id}",
                content=json.dumps(market_research["competitors"], ensure_ascii=False),
                category="competitive_analysis",
                tags=["конкуренты", "анализ", task_id],
                source=f"business_result_{task_id}",
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            await self.store_knowledge_entry(entry)
    
    async def _extract_business_plan_knowledge(self, task_id: str, business_plan: Dict[str, Any]):
        """
        Извлечение знаний из бизнес-плана
        """
        # Создаем запись о финансовом плане
        if "financial_plan" in business_plan:
            entry = KnowledgeEntry(
                id=f"financial_plan_{task_id}",
                title=f"Финансовый план - {task_id}",
                content=json.dumps(business_plan["financial_plan"], ensure_ascii=False),
                category="financial_planning",
                tags=["финансы", "планирование", task_id],
                source=f"business_result_{task_id}",
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            await self.store_knowledge_entry(entry)
    
    async def _extract_marketing_knowledge(self, task_id: str, marketing_strategy: Dict[str, Any]):
        """
        Извлечение знаний из маркетинговой стратегии
        """
        # Создаем запись о каналах маркетинга
        if "marketing_channels" in marketing_strategy:
            entry = KnowledgeEntry(
                id=f"marketing_channels_{task_id}",
                title=f"Маркетинговые каналы - {task_id}",
                content=json.dumps(marketing_strategy["marketing_channels"], ensure_ascii=False),
                category="marketing_strategy",
                tags=["маркетинг", "каналы", task_id],
                source=f"business_result_{task_id}",
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            await self.store_knowledge_entry(entry)
    
    async def store_agent_result(self, task_id: str, agent_type: AgentType, result: AgentResult):
        """
        Сохранение результата работы агента
        """
        if task_id not in self.agent_results:
            self.agent_results[task_id] = []
        
        self.agent_results[task_id].append(result)
        
        # Создаем запись в базе знаний
        entry = KnowledgeEntry(
            id=f"agent_result_{agent_type.value}_{task_id}",
            title=f"Результат {agent_type.value} - {task_id}",
            content=json.dumps(result.result, ensure_ascii=False),
            category=f"agent_{agent_type.value}",
            tags=[agent_type.value, "результат", task_id],
            source=f"agent_{agent_type.value}",
            confidence=0.9,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        await self.store_knowledge_entry(entry)
        
        logger.info(f"Сохранен результат агента {agent_type.value} для задачи {task_id}")
    
    async def get_business_result(self, task_id: str) -> Optional[BusinessResult]:
        """
        Получение результата создания бизнеса
        """
        return self.business_results.get(task_id)
    
    async def get_agent_results(self, task_id: str) -> List[AgentResult]:
        """
        Получение результатов агентов для задачи
        """
        return self.agent_results.get(task_id, [])
    
    async def get_related_knowledge(self, entry_id: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Получение связанных знаний
        """
        related_ids = self.graph_store.get(entry_id, [])
        related_entries = []
        
        for related_id in related_ids[:limit]:
            if related_id in self.document_store:
                related_entries.append(self.document_store[related_id])
        
        return related_entries
    
    async def get_knowledge_by_category(self, category: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Получение знаний по категории
        """
        results = []
        for entry_id, entry_data in self.document_store.items():
            if entry_data.get("category") == category:
                results.append(entry_data)
        
        return results[:limit]
    
    async def get_statistics(self) -> Dict[str, Any]:
        """
        Получение статистики базы знаний
        """
        categories = {}
        sources = {}
        
        for entry_data in self.document_store.values():
            category = entry_data.get("category", "unknown")
            source = entry_data.get("source", "unknown")
            
            categories[category] = categories.get(category, 0) + 1
            sources[source] = sources.get(source, 0) + 1
        
        return {
            "total_entries": len(self.document_store),
            "vector_entries": len(self.vector_store),
            "graph_connections": sum(len(connections) for connections in self.graph_store.values()),
            "business_results": len(self.business_results),
            "categories": categories,
            "sources": sources,
            "last_updated": datetime.now().isoformat()
        }
    
    async def health_check(self) -> Dict[str, Any]:
        """
        Проверка здоровья базы знаний
        """
        try:
            stats = await self.get_statistics()
            return {
                "status": "healthy",
                "initialized": self.is_initialized,
                "statistics": stats
            }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "initialized": self.is_initialized
            }
    
    async def cleanup_old_entries(self, days: int = 30):
        """
        Очистка старых записей
        """
        cutoff_date = datetime.now() - timedelta(days=days)
        
        entries_to_remove = []
        for entry_id, entry_data in self.document_store.items():
            created_at = datetime.fromisoformat(entry_data.get("created_at", datetime.now().isoformat()))
            if created_at < cutoff_date:
                entries_to_remove.append(entry_id)
        
        for entry_id in entries_to_remove:
            del self.document_store[entry_id]
            if entry_id in self.vector_store:
                del self.vector_store[entry_id]
            if entry_id in self.graph_store:
                del self.graph_store[entry_id]
        
        logger.info(f"Удалено {len(entries_to_remove)} старых записей из базы знаний")