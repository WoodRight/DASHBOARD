from fastapi import APIRouter
from pydantic import BaseModel
from sqlalchemy import select
from app.core.deps import DbSession, CurrentUser
from app.models import Alert

router = APIRouter()


class AlertIn(BaseModel):
    metric_key: str
    scope: dict = {}
    condition: dict
    channels: dict = {"email": True}


@router.get("")
async def list_alerts(db: DbSession, user: CurrentUser):
    rows = (await db.execute(select(Alert).where(Alert.org_id == user.org_id))).scalars().all()
    return [
        {"id": str(a.id), "metric_key": a.metric_key, "condition": a.condition,
         "channels": a.channels, "status": a.status}
        for a in rows
    ]


@router.post("", status_code=201)
async def create_alert(data: AlertIn, db: DbSession, user: CurrentUser):
    a = Alert(
        org_id=user.org_id, metric_key=data.metric_key,
        scope=data.scope, condition=data.condition, channels=data.channels,
        owner_id=user.user_id,
    )
    db.add(a)
    await db.commit()
    await db.refresh(a)
    return {"id": str(a.id)} 
