from uuid import UUID
from fastapi import APIRouter
from sqlalchemy import select
from app.core.deps import DbSession, CurrentUser
from app.core.errors import NotFound
from app.models import Dashboard, Widget
from app.schemas.dashboard import DashboardCreate, DashboardOut, WidgetOut, WidgetPosition
from app.services.template_service import instantiate_template

router = APIRouter()


@router.get("", response_model=list[DashboardOut])
async def list_dashboards(db: DbSession, user: CurrentUser):
    rows = (await db.execute(
        select(Dashboard).where(Dashboard.org_id == user.org_id).order_by(Dashboard.created_at.desc())
    )).scalars().all()
    return [
        DashboardOut(
            id=d.id, title=d.title, template_key=d.template_key,
            layout=d.layout, filters=d.filters, widgets=[],
        )
        for d in rows
    ]


@router.post("", response_model=DashboardOut, status_code=201)
async def create_dashboard(data: DashboardCreate, db: DbSession, user: CurrentUser):
    dash = Dashboard(
        org_id=user.org_id,
        title=data.title,
        template_key=data.template_key,
        filters=data.filters,
        created_by=user.user_id,
    )
    db.add(dash)
    await db.flush()

    if data.template_key:
        for w in instantiate_template(data.template_key):
            db.add(Widget(dashboard_id=dash.id, **w))

    await db.commit()
    await db.refresh(dash)

    widgets = (await db.execute(select(Widget).where(Widget.dashboard_id == dash.id))).scalars().all()
    return DashboardOut(
        id=dash.id, title=dash.title, template_key=dash.template_key,
        layout=dash.layout, filters=dash.filters,
        widgets=[
            WidgetOut(id=w.id, type=w.type, title=w.title,
                      position=WidgetPosition(**w.position), config=w.config)
            for w in widgets
        ],
    )


@router.get("/{dash_id}", response_model=DashboardOut)
async def get_dashboard(dash_id: UUID, db: DbSession, user: CurrentUser):
    dash = (await db.execute(
        select(Dashboard).where(Dashboard.id == dash_id, Dashboard.org_id == user.org_id)
    )).scalar_one_or_none()
    if not dash:
        raise NotFound("Дашборд не найден")

    widgets = (await db.execute(select(Widget).where(Widget.dashboard_id == dash.id))).scalars().all()
    return DashboardOut(
        id=dash.id, title=dash.title, template_key=dash.template_key,
        layout=dash.layout, filters=dash.filters,
        widgets=[
            WidgetOut(id=w.id, type=w.type, title=w.title,
                      position=WidgetPosition(**w.position), config=w.config)
            for w in widgets
        ],
    ) 
