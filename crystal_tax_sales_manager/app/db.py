from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from .config import get_settings


class Base(DeclarativeBase):
    pass


def get_engine():
    settings = get_settings()
    return create_async_engine(settings.database_url, echo=False, future=True)


async_session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
    bind=get_engine(), expire_on_commit=False, autoflush=False, autocommit=False
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    session: AsyncSession = async_session_factory()
    try:
        yield session
    finally:
        await session.close()
