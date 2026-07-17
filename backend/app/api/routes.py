from datetime import date, time
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.agent.graph import run_agent
from app.database.database import get_db
from app.database.models import Interaction
from app.schemas.interaction import (
    ChatRequest,
    ChatResponse,
    InteractionResponse,
)


router = APIRouter()


def serialize_interaction(
    interaction: Interaction,
) -> dict[str, Any]:

    return {
        "id": interaction.id,
        "hcp_name": interaction.hcp_name,
        "interaction_type": interaction.interaction_type,
        "interaction_date": (
            interaction.interaction_date.isoformat()
            if interaction.interaction_date
            else None
        ),
        "interaction_time": (
            interaction.interaction_time.strftime("%H:%M")
            if interaction.interaction_time
            else None
        ),
        "attendees": interaction.attendees or [],
        "topics_discussed": interaction.topics_discussed or [],
        "materials_distributed": (
            interaction.materials_distributed or []
        ),
        "sentiment": interaction.sentiment,
        "outcomes": interaction.outcomes,
        "follow_up_actions": interaction.follow_up_actions or [],
        "ai_suggested_follow_ups": (
            interaction.ai_suggested_follow_ups or []
        ),
        "summary": interaction.summary,
    }


def parse_date(value):
    if not value:
        return None

    if isinstance(value, date):
        return value

    return date.fromisoformat(value)


def parse_time(value):
    if not value:
        return None

    if isinstance(value, time):
        return value

    return time.fromisoformat(value)


def apply_updates(
    interaction: Interaction,
    updates: dict[str, Any],
):
    allowed_fields = {
        "hcp_name",
        "interaction_type",
        "interaction_date",
        "interaction_time",
        "attendees",
        "topics_discussed",
        "materials_distributed",
        "sentiment",
        "outcomes",
        "follow_up_actions",
        "ai_suggested_follow_ups",
        "summary",
    }

    for key, value in updates.items():
        if key not in allowed_fields:
            continue

        if key == "interaction_date":
            value = parse_date(value)

        elif key == "interaction_time":
            value = parse_time(value)

        setattr(interaction, key, value)


@router.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "AIVOA AI HCP CRM Backend",
    }


@router.post(
    "/api/chat",
    response_model=ChatResponse,
)
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
):
    current_interaction = dict(
        request.current_interaction or {}
    )

    db_interaction = None

    if request.interaction_id is not None:
        db_interaction = db.get(
            Interaction,
            request.interaction_id,
        )

        if not db_interaction:
            raise HTTPException(
                status_code=404,
                detail="Interaction not found.",
            )

        stored_state = serialize_interaction(db_interaction)

        current_interaction = {
            **stored_state,
            **current_interaction,
        }

    try:
        agent_result = run_agent(
            message=request.message,
            current_interaction=current_interaction,
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"AI agent failed: {str(exc)}",
        ) from exc

    tool_used = agent_result.get("tool_used")
    payload = agent_result.get("payload", {})

    updates = payload.get("updates", {})
    append_data = payload.get("append", {})

    merged_state = {
        **current_interaction,
        **updates,
    }

    for field, new_items in append_data.items():
        existing_items = merged_state.get(field) or []

        merged_state[field] = [
            *existing_items,
            *new_items,
        ]

    if tool_used == "log_interaction":
        db_interaction = Interaction()

        apply_updates(
            db_interaction,
            merged_state,
        )

        db.add(db_interaction)

    elif db_interaction is not None:
        apply_updates(
            db_interaction,
            merged_state,
        )

    elif tool_used is not None:
        db_interaction = Interaction()

        apply_updates(
            db_interaction,
            merged_state,
        )

        db.add(db_interaction)

    if db_interaction is not None:
        try:
            db.commit()
            db.refresh(db_interaction)

        except Exception as exc:
            db.rollback()

            raise HTTPException(
                status_code=500,
                detail=f"Database operation failed: {str(exc)}",
            ) from exc

        merged_state = serialize_interaction(db_interaction)

    return ChatResponse(
        message=payload.get(
            "assistant_message",
            "Request processed successfully.",
        ),
        tool_used=tool_used,
        interaction_id=(
            db_interaction.id
            if db_interaction
            else request.interaction_id
        ),
        interaction=merged_state,
    )


@router.get(
    "/api/interactions",
    response_model=list[InteractionResponse],
)
def get_interactions(
    db: Session = Depends(get_db),
):
    statement = (
        select(Interaction)
        .order_by(Interaction.created_at.desc())
    )

    interactions = db.scalars(statement).all()

    return interactions


@router.get(
    "/api/interactions/{interaction_id}",
    response_model=InteractionResponse,
)
def get_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
):
    interaction = db.get(
        Interaction,
        interaction_id,
    )

    if not interaction:
        raise HTTPException(
            status_code=404,
            detail="Interaction not found.",
        )

    return interaction