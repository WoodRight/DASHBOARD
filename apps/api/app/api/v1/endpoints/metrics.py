from fastapi import APIRouter
from sqlalchemy import select, or_
from app.core.deps import DbSession, CurrentUser
from app.models import Metric

router = APIRouter()


@router.get("/catalog")
async def catalog(db: DbSession, user: CurrentUser):
    rows = (await db.execute(
        select(Metric).where(or_(Metric.is_system == True, Metric.org_id == user.org_id))
    )).scalars().all()
    return [
        {"key": m.key, "name": m.name, "definition": m.definition, "is_system": m.is_system}
        for m in rows
    ] 
