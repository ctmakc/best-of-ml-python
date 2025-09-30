from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .db import get_db_session
from .models import Lead
from .schemas import LeadCreate, LeadOut, ChatMessage, ChatResponse
from .chat import respond


router = APIRouter()


@router.post("/leads", response_model=LeadOut, status_code=status.HTTP_201_CREATED)
async def create_lead(payload: LeadCreate, session: AsyncSession = Depends(get_db_session)):
    lead = Lead(
        full_name=payload.full_name,
        email=payload.email,
        phone=payload.phone,
        source=payload.source,
        message=payload.message,
    )
    session.add(lead)
    await session.commit()
    await session.refresh(lead)
    return lead


@router.get("/leads", response_model=list[LeadOut])
async def list_leads(session: AsyncSession = Depends(get_db_session)):
    leads = (await session.execute(select(Lead).order_by(Lead.created_at.desc()))).scalars().all()
    return leads


@router.post("/chat", response_model=ChatResponse)
async def chat(payload: ChatMessage) -> ChatResponse:
    return respond(payload)
