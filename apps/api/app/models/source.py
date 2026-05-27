import enum
import uuid
import datetime as dt
from sqlalchemy import String, Integer, ForeignKey, DateTime, Enum
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
from app.models._mixins import UUIDPK, Timestamps


class SourceTypeEnum(str, enum.Enum):
    excel = "excel"
    csv = "csv"
    gsheets = "gsheets"
    postgres = "postgres"
    mysql = "mysql"
    bitrix24 = "bitrix24"
    amocrm = "amocrm"
    onec_erp = "onec_erp"
    onec_ut = "onec_ut"


class DataSource(Base, UUIDPK, Timestamps):
    __tablename__ = "data_sources"
    __table_args__ = {"schema": "app"}

    org_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("app.organizations.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    type: Mapped[SourceTypeEnum] = mapped_column(
        Enum(SourceTypeEnum, name="source_type", schema="app", create_type=False),
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(32), default="pending")
    config: Mapped[dict] = mapped_column(JSONB, default=dict)
    last_sync_at: Mapped[dt.datetime | None] = mapped_column(DateTime(timezone=True))


class Upload(Base, UUIDPK, Timestamps):
    __tablename__ = "uploads"
    __table_args__ = {"schema": "app"}

    org_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("app.organizations.id", ondelete="CASCADE"),
        index=True,
    )
    source_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("app.data_sources.id")
    )
    filename: Mapped[str | None] = mapped_column(String(255))
    storage_key: Mapped[str | None] = mapped_column(String(500))
    rows: Mapped[int | None] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(32), default="pending") 
