from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
from app.models._mixins import UUIDPK, Timestamps


class User(Base, UUIDPK, Timestamps):
    __tablename__ = "users"
    __table_args__ = {"schema": "app"}

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password_hash: Mapped[str | None] = mapped_column(String(255))
    full_name: Mapped[str | None] = mapped_column(String(200))
    locale: Mapped[str] = mapped_column(String(8), default="ru") 
