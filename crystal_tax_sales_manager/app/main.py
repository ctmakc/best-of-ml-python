from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncEngine

from .config import get_settings
from .db import Base, get_engine, async_session_factory
from .followup import start_scheduler
from .routers import router
from .static import mount_static


@asynccontextmanager
async def lifespan(app: FastAPI):
    engine: AsyncEngine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    scheduler = start_scheduler(lambda: async_session_factory())
    try:
        yield
    finally:
        scheduler.shutdown(wait=False)


def build_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, lifespan=lifespan)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(router)
    mount_static(app)
    return app


app = build_app()
