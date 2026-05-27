from fastapi import APIRouter
from sqlalchemy import select
from app.core.deps import DbSession, CurrentUser
from app.models import Organization

router = APIRouter()


@router.get("/current")
async def current(db: DbSession, user: CurrentUser):
    org = (await db.execute(select(Organization).where(Organization.id == user.org_id))).scalar_one()
    return {"id": str(org.id), "name": org.name, "slug": org.slug, "industry": org.industry} 
