import uuid
from sqlalchemy import String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
from app.models._mixins import UUIDPK, Timestamps


class ScheduledReport(Base, UUIDPK, Timestamps):
    __tablename__ = "scheduled_reports"
    __table_args__ = {"schema": "app"}

    org_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False, index=True)
    dashboard_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("app.dashboards.id", ondelete="CASCADE")
    )
    schedule_cron: Mapped[str] = mapped_column(String(80), nullable=False)
    format: Mapped[str] = mapped_column(String(8), nullable=False)
    recipients: Mapped[dict] = mapped_column(JSONB, nullable=False)
    status: Mapped[str] = mapped_column(String(16), default="active") 
