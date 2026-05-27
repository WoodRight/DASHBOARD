 
from uuid import UUID
from fastapi import APIRouter
from pydantic import BaseModel
from sqlalchemy import select
from app.core.deps import DbSession, CurrentUser
from app.models import ScheduledReport

router = APIRouter()


class ReportIn(BaseModel):
    dashboard_id: UUID
    schedule_cron: str
    format: str = "pdf"
    recipients: list[str]


@router.get("")
async def list_reports(db: DbSession, user: CurrentUser):
    rows = (await db.execute(
        select(ScheduledReport).where(ScheduledReport.org_id == user.org_id)
    )).scalars().all()
    return [
        {"id": str(r.id), "dashboard_id": str(r.dashboard_id), "format": r.format,
         "schedule_cron": r.schedule_cron, "status": r.status}
        for r in rows
    ]


@router.post("", status_code=201)
async def create_report(data: ReportIn, db: DbSession, user: CurrentUser):
    r = ScheduledReport(
        org_id=user.org_id, dashboard_id=data.dashboard_id,
        schedule_cron=data.schedule_cron, format=data.format,
        recipients={"emails": data.recipients},
    )
    db.add(r)
    await db.commit()
    await db.refresh(r)
    return {"id": str(r.id)}s