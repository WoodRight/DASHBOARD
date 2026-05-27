import uuid
from sqlalchemy import String, Boolean, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
from app.models._mixins import UUIDPK, Timestamps


class Metric(Base, UUIDPK, Timestamps):
    __tablename__ = "metrics"
    __table_args__ = (UniqueConstraint("org_id", "key"), {"schema": "app"})

    org_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), nullable=True)
    key: Mapped[str] = mapped_column(String(80), nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    definition: Mapped[dict] = mapped_column(JSONB, nullable=False)
    is_system: Mapped[bool] = mapped_column(Boolean, default=False) 
