import uuid
from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
from app.models._mixins import UUIDPK, Timestamps


class Alert(Base, UUIDPK, Timestamps):
    __tablename__ = "alerts"
    __table_args__ = {"schema": "app"}

    org_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False, index=True)
    metric_key: Mapped[str] = mapped_column(String(80), nullable=False)
    scope: Mapped[dict] = mapped_column(JSONB, default=dict)
    condition: Mapped[dict] = mapped_column(JSONB, nullable=False)
    channels: Mapped[dict] = mapped_column(JSONB, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="active")
    owner_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True)) 
