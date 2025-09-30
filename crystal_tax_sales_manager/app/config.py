from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Crystal.tax Sales Manager"
    environment: Literal["dev", "prod", "test"] = "dev"
    database_url: str = "sqlite+aiosqlite:///./sales.db"

    smtp_host: str | None = None
    smtp_port: int | None = None
    smtp_username: str | None = None
    smtp_password: str | None = None
    smtp_from_email: str | None = None
    smtp_use_tls: bool = True

    followup_initial_delay_hours: int = 24
    followup_interval_hours: int = 48
    followup_max_messages: int = 3

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
