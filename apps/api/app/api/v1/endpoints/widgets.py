from uuid import UUID
from fastapi import APIRouter
from sqlalchemy import select
from app.core.deps import DbSession, CurrentUser
from app.core.errors import NotFound
from app.models import Widget, Dashboard
from app.schemas.dashboard import WidgetQueryIn
from app.services.query_engine import run_widget_query

router = APIRouter()


@router.post("/{widget_id}/query")
async def query_widget(widget_id: UUID, data: WidgetQueryIn, db: DbSession, user: CurrentUser):
    w = (await db.execute(
        select(Widget).join(Dashboard, Dashboard.id == Widget.dashboard_id)
        .where(Widget.id == widget_id, Dashboard.org_id == user.org_id)
    )).scalar_one_or_none()
    if not w:
        raise NotFound("Виджет не найден")
    return await run_widget_query(db, str(user.org_id), w.config, data.filters) 
