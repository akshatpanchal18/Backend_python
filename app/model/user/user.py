from __future__ import annotations

from uuid import uuid4
from datetime import datetime

from sqlalchemy import (
    String,
    Boolean,
    DateTime,
    func,
    Integer
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.config.db import Base


class User(Base):
    __tablename__ = "users"

    # Primary Key
    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4())
    )

    # Basic Information
    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    mobile_number: Mapped[str] = mapped_column(
    String(20),
    unique=True,
    index=True,
    nullable=False,
    )

    password:Mapped[str]=mapped_column(
        String(255),
        nullable=True
    )

    # Status
    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )
    is_email_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )
    is_mobile_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    is_superuser: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    # Audit Fields
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # Relationships
    sessions = relationship(
        "UserSession",
        back_populates="user",
        cascade="all, delete-orphan"
    )
    address = relationship(
        "Address",
        back_populates="user",
        cascade="all, delete-orphan"
    )