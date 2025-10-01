"""Knowledge Base Manager - handles storage and retrieval of agent knowledge."""

from typing import List, Dict, Any, Optional
import asyncio
from datetime import datetime
from loguru import logger

import asyncpg
from sentence_transformers import SentenceTransformer
import numpy as np

from config.settings import settings


class KnowledgeBaseManager:
    """Manages the vector knowledge base for agents."""
    
    def __init__(self):
        self.embedding_model = None
        self.db_pool = None
        self._initialized = False
    
    async def initialize(self):
        """Initialize the knowledge base."""
        if self._initialized:
            return
        
        try:
            # Initialize embedding model
            logger.info(f"Loading embedding model: {settings.embedding_model}")
            self.embedding_model = SentenceTransformer(settings.embedding_model)
            
            # Initialize database connection pool
            self.db_pool = await asyncpg.create_pool(
                settings.database_url,
                min_size=2,
                max_size=10
            )
            
            # Create tables if they don't exist
            await self._create_tables()
            
            self._initialized = True
            logger.info("Knowledge base initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize knowledge base: {e}")
            raise
    
    async def _create_tables(self):
        """Create necessary database tables."""
        async with self.db_pool.acquire() as conn:
            # Enable pgvector extension
            await conn.execute("CREATE EXTENSION IF NOT EXISTS vector;")
            
            # Create knowledge base table
            await conn.execute(f"""
                CREATE TABLE IF NOT EXISTS knowledge_base (
                    id SERIAL PRIMARY KEY,
                    content TEXT NOT NULL,
                    embedding vector({settings.vector_dimension}),
                    metadata JSONB,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            
            # Create index for vector similarity search
            await conn.execute("""
                CREATE INDEX IF NOT EXISTS knowledge_base_embedding_idx 
                ON knowledge_base 
                USING ivfflat (embedding vector_cosine_ops)
                WITH (lists = 100);
            """)
            
            # Create index for metadata queries
            await conn.execute("""
                CREATE INDEX IF NOT EXISTS knowledge_base_metadata_idx 
                ON knowledge_base 
                USING gin (metadata);
            """)
            
            logger.info("Database tables created successfully")
    
    async def add_document(
        self,
        content: str,
        metadata: Dict[str, Any] = None
    ) -> int:
        """Add a document to the knowledge base."""
        if not self._initialized:
            await self.initialize()
        
        try:
            # Generate embedding
            embedding = self.embedding_model.encode(content)
            embedding_list = embedding.tolist()
            
            # Store in database
            async with self.db_pool.acquire() as conn:
                doc_id = await conn.fetchval("""
                    INSERT INTO knowledge_base (content, embedding, metadata)
                    VALUES ($1, $2, $3)
                    RETURNING id;
                """, content, embedding_list, metadata or {})
            
            logger.debug(f"Added document to knowledge base: ID {doc_id}")
            return doc_id
            
        except Exception as e:
            logger.error(f"Failed to add document: {e}")
            raise
    
    async def search(
        self,
        query: str,
        top_k: int = 10,
        filter_metadata: Dict[str, Any] = None
    ) -> List[Dict[str, Any]]:
        """Search for relevant documents in the knowledge base."""
        if not self._initialized:
            await self.initialize()
        
        try:
            # Generate query embedding
            query_embedding = self.embedding_model.encode(query)
            query_embedding_list = query_embedding.tolist()
            
            # Build SQL query
            sql = """
                SELECT 
                    id,
                    content,
                    metadata,
                    1 - (embedding <=> $1) as similarity,
                    created_at
                FROM knowledge_base
            """
            
            params = [query_embedding_list]
            
            # Add metadata filtering if specified
            if filter_metadata:
                conditions = []
                for i, (key, value) in enumerate(filter_metadata.items(), start=2):
                    conditions.append(f"metadata->>'{key}' = ${i}")
                    params.append(value)
                
                if conditions:
                    sql += " WHERE " + " AND ".join(conditions)
            
            sql += f" ORDER BY embedding <=> $1 LIMIT {top_k};"
            
            # Execute search
            async with self.db_pool.acquire() as conn:
                rows = await conn.fetch(sql, *params)
            
            results = []
            for row in rows:
                results.append({
                    "id": row["id"],
                    "content": row["content"],
                    "metadata": row["metadata"],
                    "similarity": float(row["similarity"]),
                    "created_at": row["created_at"].isoformat()
                })
            
            logger.debug(f"Found {len(results)} relevant documents")
            return results
            
        except Exception as e:
            logger.error(f"Search failed: {e}")
            return []
    
    async def update_document(
        self,
        doc_id: int,
        content: str = None,
        metadata: Dict[str, Any] = None
    ):
        """Update an existing document."""
        if not self._initialized:
            await self.initialize()
        
        updates = []
        params = []
        param_count = 1
        
        if content is not None:
            # Generate new embedding
            embedding = self.embedding_model.encode(content)
            embedding_list = embedding.tolist()
            
            updates.append(f"content = ${param_count}")
            params.append(content)
            param_count += 1
            
            updates.append(f"embedding = ${param_count}")
            params.append(embedding_list)
            param_count += 1
        
        if metadata is not None:
            updates.append(f"metadata = ${param_count}")
            params.append(metadata)
            param_count += 1
        
        if not updates:
            return
        
        updates.append("updated_at = CURRENT_TIMESTAMP")
        params.append(doc_id)
        
        sql = f"""
            UPDATE knowledge_base 
            SET {', '.join(updates)}
            WHERE id = ${param_count};
        """
        
        async with self.db_pool.acquire() as conn:
            await conn.execute(sql, *params)
        
        logger.debug(f"Updated document ID {doc_id}")
    
    async def delete_document(self, doc_id: int):
        """Delete a document from the knowledge base."""
        if not self._initialized:
            await self.initialize()
        
        async with self.db_pool.acquire() as conn:
            await conn.execute(
                "DELETE FROM knowledge_base WHERE id = $1;",
                doc_id
            )
        
        logger.debug(f"Deleted document ID {doc_id}")
    
    async def get_statistics(self) -> Dict[str, Any]:
        """Get knowledge base statistics."""
        if not self._initialized:
            await self.initialize()
        
        async with self.db_pool.acquire() as conn:
            total_docs = await conn.fetchval(
                "SELECT COUNT(*) FROM knowledge_base;"
            )
            
            agent_stats = await conn.fetch("""
                SELECT 
                    metadata->>'agent_type' as agent_type,
                    COUNT(*) as count
                FROM knowledge_base
                WHERE metadata->>'agent_type' IS NOT NULL
                GROUP BY metadata->>'agent_type';
            """)
        
        return {
            "total_documents": total_docs,
            "by_agent_type": {row["agent_type"]: row["count"] for row in agent_stats}
        }
    
    async def close(self):
        """Close database connections."""
        if self.db_pool:
            await self.db_pool.close()
            logger.info("Knowledge base connections closed")
