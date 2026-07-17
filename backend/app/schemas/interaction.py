from datetime import date, datetime, time
from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field


class InteractionData(BaseModel):
    hcp_name: Optional[str] = None
    interaction_type: Optional[str] = None
    interaction_date: Optional[date] = None
    interaction_time: Optional[time] = None

    attendees: list[str] = Field(default_factory=list)
    topics_discussed: list[str] = Field(default_factory=list)
    materials_distributed: list[str] = Field(default_factory=list)

    sentiment: Optional[str] = None
    outcomes: Optional[str] = None

    follow_up_actions: list[Any] = Field(default_factory=list)
    ai_suggested_follow_ups: list[str] = Field(default_factory=list)

    summary: Optional[str] = None


class InteractionResponse(InteractionData):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        max_length=5000,
    )

    interaction_id: Optional[int] = None

    current_interaction: dict[str, Any] = Field(
        default_factory=dict,
    )


class ChatResponse(BaseModel):
    message: str
    tool_used: Optional[str] = None
    interaction_id: Optional[int] = None
    interaction: dict[str, Any] = Field(default_factory=dict)