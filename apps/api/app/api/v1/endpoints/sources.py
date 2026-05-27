from fastapi import APIRouter
from pydantic import BaseModel
from sqlalchemy import select
from typing import Any
from app.core.deps import DbSession, CurrentUser
from app.models import DataSource

router = APIRouter()


class SourceIn(BaseModel):
    type: str
    name: str
    config: dict[str, Any] = {}


class SourceOut(BaseModel):
    id: str
    type: str
    name: str
    status: str


@router.get("", response_model=list[SourceOut])
async def list_sources(db: DbSession, user: CurrentUser):
    rows = (await db.execute(select(DataSource).where(DataSource.org_id == user.org_id))).scalars().all()
    return [SourceOut(id=str(s.id), type=s.type.value, name=s.name, status=s.status) for s in rows]


@router.post("", response_model=SourceOut, status_code=201)
async def create_source(data: SourceIn, db: DbSession, user: CurrentUser):
    src = DataSource(
        org_id=user.org_id, type=data.type, name=data.name,
        config=data.config, status="connected",
    )
    db.add(src)
    await db.commit()
    await db.refresh(src)
    return SourceOut(id=str(src.id), type=src.type.value, name=src.name, status=src.status) 
