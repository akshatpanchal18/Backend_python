from __future__ import annotations

from uuid import uuid4
from datetime import datetime

from sqlalchemy import (
    String,
    Boolean,
    DateTime,
    ForeignKey,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.config.db import Base


class UserSession(Base):
    __tablename__ = "user_sessions"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4())
    )

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        index=True,
        nullable=False
    )

    refresh_token_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
 
    device_name: Mapped[str | None] = mapped_column(
        String(200)
    )

    device_os: Mapped[str | None] = mapped_column(
        String(100)
    )

    browser: Mapped[str | None] = mapped_column(
        String(100)
    )

    ip_address: Mapped[str | None] = mapped_column(
        String(50)
    )

    user_agent: Mapped[str | None] = mapped_column(
        String(500)
    )

    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
    )

    last_used_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    is_revoked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    user = relationship(
        "User",
        back_populates="sessions"
    )