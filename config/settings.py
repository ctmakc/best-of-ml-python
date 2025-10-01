"""Configuration settings for the agent orchestration system."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings."""
    
    # API Keys
    openai_api_key: str
    anthropic_api_key: Optional[str] = None
    
    # Database
    database_url: str = "postgresql://agent_user:agent_pass@localhost:5432/agent_orchestrator"
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # Agent Configuration
    default_model: str = "gpt-4-turbo-preview"
    anthropic_model: str = "claude-3-5-sonnet-20241022"
    max_parallel_agents: int = 5
    task_timeout: int = 3600
    
    # Knowledge Base
    embedding_model: str = "sentence-transformers/all-mpnet-base-v2"
    vector_dimension: int = 768
    top_k_results: int = 10
    
    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/orchestrator.log"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
