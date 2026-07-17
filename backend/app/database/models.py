from datetime import date, datetime, time
from typing import Optional

from sqlalchemy import Date, DateTime, String, Text, Time, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )

    hcp_name: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )

    interaction_type: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )

    interaction_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )

    interaction_time: Mapped[Optional[time]] = mapped_column(
        Time,
        nullable=True,
    )

    attendees: Mapped[list] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    topics_discussed: Mapped[list] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    materials_distributed: Mapped[list] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    sentiment: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )

    outcomes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    follow_up_actions: Mapped[list] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    ai_suggested_follow_ups: Mapped[list] = mapped_column(
        JSONB,
        default=list,
        nullable=False,
    )

    summary: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )