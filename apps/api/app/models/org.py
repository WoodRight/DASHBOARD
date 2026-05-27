import enum
import uuid
from sqlalchemy import String, ForeignKey, UniqueConstraint, Enum
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
from app.models._mixins import UUIDPK, Timestamps


class RoleEnum(str, enum.Enum):
    admin = "admin"
    executive = "executive"
    manager = "manager"
    guest = "guest"


class Organization(Base, UUIDPK, Timestamps):
    __tablename__ = "organizations"
    __table_args__ = {"schema": "app"}

    name: Mapped[str] = mapped_column(String(200), nullable=False)
    slug: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    industry: Mapped[str | None] = mapped_column(String(80))


class Membership(Base, UUIDPK, Timestamps):
    __tablename__ = "memberships"
    __table_args__ = (UniqueConstraint("org_id", "user_id"), {"schema": "app"})

    org_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("app.organizations.id", ondelete="CASCADE"),
        nullable=False,
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("app.users.id", ondelete="CASCADE"),
        nullable=False,
    )
    role: Mapped[RoleEnum] = mapped_column(
        Enum(RoleEnum, name="role_enum", schema="app", create_type=False),
        nullable=False,
    )
    scope: Mapped[dict] = mapped_column(JSONB, default=dict) 
