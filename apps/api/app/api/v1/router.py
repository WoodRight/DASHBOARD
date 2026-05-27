from fastapi import APIRouter
from app.api.v1.endpoints import (
    auth, orgs, dashboards, widgets, metrics, sources, alerts, reports,
)

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(orgs.router, prefix="/orgs", tags=["orgs"])
api_router.include_router(sources.router, prefix="/sources", tags=["sources"])
api_router.include_router(dashboards.router, prefix="/dashboards", tags=["dashboards"])
api_router.include_router(widgets.router, prefix="/widgets", tags=["widgets"])
api_router.include_router(metrics.router, prefix="/metrics", tags=["metrics"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
api_router.include_router(reports.router, prefix="/reports", tags=["reports"]) 
