"""Initialize the database for the orchestration system."""

import asyncio
import asyncpg
from loguru import logger

from config.settings import settings


async def init_database():
    """Initialize PostgreSQL database with pgvector extension."""
    
    logger.info("Initializing database...")
    
    try:
        # Connect to database
        conn = await asyncpg.connect(settings.database_url)
        
        logger.info("Connected to database")
        
        # Enable pgvector extension
        await conn.execute("CREATE EXTENSION IF NOT EXISTS vector;")
        logger.info("✓ pgvector extension enabled")
        
        # Create knowledge_base table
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
        logger.info("✓ knowledge_base table created")
        
        # Create indexes
        await conn.execute("""
            CREATE INDEX IF NOT EXISTS knowledge_base_embedding_idx 
            ON knowledge_base 
            USING ivfflat (embedding vector_cosine_ops)
            WITH (lists = 100);
        """)
        logger.info("✓ Vector similarity index created")
        
        await conn.execute("""
            CREATE INDEX IF NOT EXISTS knowledge_base_metadata_idx 
            ON knowledge_base 
            USING gin (metadata);
        """)
        logger.info("✓ Metadata index created")
        
        # Create missions table for tracking
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS missions (
                id SERIAL PRIMARY KEY,
                mission_id VARCHAR(100) UNIQUE NOT NULL,
                goal TEXT NOT NULL,
                status VARCHAR(50),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                completed_at TIMESTAMP,
                execution_time FLOAT,
                results JSONB
            );
        """)
        logger.info("✓ missions table created")
        
        await conn.close()
        
        logger.info("\n✓ Database initialization complete!")
        logger.info("You can now run: python main.py")
        
    except Exception as e:
        logger.error(f"Database initialization failed: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(init_database())
