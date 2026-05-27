from pydantic import BaseModel, Field
from uuid import UUID
from typing import Any


class WidgetPosition(BaseModel):
    x: int = Field(ge=0, le=11)
    y: int = Field(ge=0)
    w: int = Field(ge=1, le=12)
    h: int = Field(ge=1, le=12)


class WidgetOut(BaseModel):
    id: UUID
    type: str
    title: str | None
    position: WidgetPosition
    config: dict[str, Any]


class DashboardCreate(BaseModel):
    title: str
    template_key: str | None = None
    filters: dict[str, Any] = {}


class DashboardOut(BaseModel):
    id: UUID
    title: str
    template_key: str | None
    layout: dict[str, Any]
    filters: dict[str, Any]
    widgets: list[WidgetOut] = []


class WidgetQueryIn(BaseModel):
    filters: dict[str, Any] = {} 
