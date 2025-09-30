from __future__ import annotations

from datetime import datetime, timedelta, timezone

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .config import get_settings
from .emailer import render_template, send_email
from .models import Lead, FollowUpMessage


async def process_followups(session: AsyncSession) -> None:
    settings = get_settings()

    stmt = select(Lead).where(Lead.status.in_(["new", "in_progress"]))
    results = (await session.execute(stmt)).scalars().all()

    now = datetime.now(timezone.utc)
    for lead in results:
        max_msgs = settings.followup_max_messages
        if lead.num_followups_sent >= max_msgs:
            continue

        if lead.last_contacted_at is None:
            eligible_time = lead.created_at + timedelta(hours=settings.followup_initial_delay_hours)
        else:
            eligible_time = lead.last_contacted_at + timedelta(hours=settings.followup_interval_hours)

        if now < eligible_time:
            continue

        subject = f"Crystal.tax — быстрый старт по налогам"
        body_html = render_template(
            "followup.html",
            full_name=lead.full_name,
            sequence_index=lead.num_followups_sent + 1,
        )

        if lead.email:
            send_email(lead.email, subject, body_html)

        lead.num_followups_sent += 1
        lead.last_contacted_at = now
        if lead.num_followups_sent >= max_msgs:
            lead.status = "nurtured"

        session.add(FollowUpMessage(
            lead_id=lead.id,
            sequence_index=lead.num_followups_sent,
            subject=subject,
            body=body_html,
        ))

    await session.commit()


def start_scheduler(session_factory):
    scheduler = AsyncIOScheduler()

    async def job():
        session: AsyncSession = session_factory()
        try:
            await process_followups(session)
        finally:
            await session.close()

    scheduler.add_job(job, "interval", minutes=5, id="followups")
    scheduler.start()
    return scheduler
