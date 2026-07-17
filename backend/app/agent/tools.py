import json
from datetime import date
from typing import Any, Optional

from langchain_core.tools import tool
from pydantic import BaseModel, Field


class LogInteractionInput(BaseModel):
    hcp_name: Optional[str] = Field(
        default=None,
        description="Name of the healthcare professional.",
    )

    interaction_type: Optional[str] = Field(
        default=None,
        description=(
            "Type of interaction, such as Meeting, Call, Email, "
            "Conference, or Virtual Meeting."
        ),
    )

    interaction_date: Optional[str] = Field(
        default=None,
        description="Interaction date in YYYY-MM-DD format.",
    )

    interaction_time: Optional[str] = Field(
        default=None,
        description="Interaction time in HH:MM format when known.",
    )

    attendees: list[str] = Field(
        default_factory=list,
        description="Other people who attended the interaction.",
    )

    topics_discussed: list[str] = Field(
        default_factory=list,
        description="Topics discussed during the interaction.",
    )

    materials_distributed: list[str] = Field(
        default_factory=list,
        description="Materials or samples shared with the HCP.",
    )

    sentiment: Optional[str] = Field(
        default=None,
        description="HCP sentiment: Positive, Neutral, or Negative.",
    )

    outcomes: Optional[str] = Field(
        default=None,
        description="Key outcomes or agreements from the interaction.",
    )


@tool(args_schema=LogInteractionInput)
def log_interaction(
    hcp_name: Optional[str] = None,
    interaction_type: Optional[str] = None,
    interaction_date: Optional[str] = None,
    interaction_time: Optional[str] = None,
    attendees: Optional[list[str]] = None,
    topics_discussed: Optional[list[str]] = None,
    materials_distributed: Optional[list[str]] = None,
    sentiment: Optional[str] = None,
    outcomes: Optional[str] = None,
) -> str:
    """
    Capture a new HCP interaction from natural-language details.

    Use this tool when a user describes a new meeting, call, email,
    conference, or other interaction with a healthcare professional.
    """

    interaction = {
        "hcp_name": hcp_name,
        "interaction_type": interaction_type or "Meeting",
        "interaction_date": interaction_date or date.today().isoformat(),
        "interaction_time": interaction_time,
        "attendees": attendees or [],
        "topics_discussed": topics_discussed or [],
        "materials_distributed": materials_distributed or [],
        "sentiment": sentiment,
        "outcomes": outcomes,
        "follow_up_actions": [],
        "ai_suggested_follow_ups": [],
        "summary": None,
    }

    return json.dumps(
        {
            "tool": "log_interaction",
            "updates": interaction,
            "assistant_message": (
                "Interaction details captured successfully. "
                "The form has been automatically populated."
            ),
        }
    )


class EditInteractionInput(BaseModel):
    hcp_name: Optional[str] = Field(
        default=None,
        description="Corrected HCP name, only when explicitly changed.",
    )

    interaction_type: Optional[str] = Field(
        default=None,
        description="Corrected interaction type.",
    )

    interaction_date: Optional[str] = Field(
        default=None,
        description="Corrected date in YYYY-MM-DD format.",
    )

    interaction_time: Optional[str] = Field(
        default=None,
        description="Corrected time in HH:MM format.",
    )

    attendees: Optional[list[str]] = Field(
        default=None,
        description="Replacement attendees list, only when changed.",
    )

    topics_discussed: Optional[list[str]] = Field(
        default=None,
        description="Replacement topics list, only when changed.",
    )

    materials_distributed: Optional[list[str]] = Field(
        default=None,
        description="Replacement materials list, only when changed.",
    )

    sentiment: Optional[str] = Field(
        default=None,
        description="Corrected sentiment.",
    )

    outcomes: Optional[str] = Field(
        default=None,
        description="Corrected interaction outcomes.",
    )


@tool(args_schema=EditInteractionInput)
def edit_interaction(
    hcp_name: Optional[str] = None,
    interaction_type: Optional[str] = None,
    interaction_date: Optional[str] = None,
    interaction_time: Optional[str] = None,
    attendees: Optional[list[str]] = None,
    topics_discussed: Optional[list[str]] = None,
    materials_distributed: Optional[list[str]] = None,
    sentiment: Optional[str] = None,
    outcomes: Optional[str] = None,
) -> str:
    """
    Edit only explicitly mentioned fields of the current HCP interaction.

    Never erase or replace unmentioned fields.
    """

    possible_updates = {
        "hcp_name": hcp_name,
        "interaction_type": interaction_type,
        "interaction_date": interaction_date,
        "interaction_time": interaction_time,
        "attendees": attendees,
        "topics_discussed": topics_discussed,
        "materials_distributed": materials_distributed,
        "sentiment": sentiment,
        "outcomes": outcomes,
    }

    updates = {
        key: value
        for key, value in possible_updates.items()
        if value is not None
    }

    return json.dumps(
        {
            "tool": "edit_interaction",
            "updates": updates,
            "assistant_message": (
                "The requested interaction details have been updated "
                "while preserving all other information."
            ),
        }
    )


class SuggestFollowUpInput(BaseModel):
    recommendation: str = Field(
        ...,
        description=(
            "A concise professional follow-up recommendation based only "
            "on the current interaction context."
        ),
    )


@tool(args_schema=SuggestFollowUpInput)
def suggest_follow_up(recommendation: str) -> str:
    """
    Suggest an appropriate CRM follow-up based on the current HCP
    interaction context.

    Use this when the user asks what they should do next.
    """

    return json.dumps(
        {
            "tool": "suggest_follow_up",
            "updates": {
                "ai_suggested_follow_ups": [recommendation],
            },
            "assistant_message": recommendation,
        }
    )


class AddFollowUpInput(BaseModel):
    description: str = Field(
        ...,
        description="Description of the follow-up task.",
    )

    due_date: Optional[str] = Field(
        default=None,
        description="Due date in YYYY-MM-DD format when available.",
    )

    action_type: Optional[str] = Field(
        default=None,
        description=(
            "Type of action, such as Meeting, Email, Call, or "
            "Send Materials."
        ),
    )


@tool(args_schema=AddFollowUpInput)
def add_follow_up_action(
    description: str,
    due_date: Optional[str] = None,
    action_type: Optional[str] = None,
) -> str:
    """
    Add a concrete follow-up task to the current HCP interaction.

    Use this when the user asks to schedule, add, or record a future
    follow-up action.
    """

    action = {
        "description": description,
        "due_date": due_date,
        "action_type": action_type,
    }

    return json.dumps(
        {
            "tool": "add_follow_up_action",
            "append": {
                "follow_up_actions": [action],
            },
            "assistant_message": (
                f"Follow-up action added: {description}"
                + (
                    f" for {due_date}."
                    if due_date
                    else "."
                )
            ),
        }
    )


class SummarizeInteractionInput(BaseModel):
    summary: str = Field(
        ...,
        description=(
            "A concise professional summary based only on the current "
            "interaction context. Do not invent facts."
        ),
    )


@tool(args_schema=SummarizeInteractionInput)
def summarize_interaction(summary: str) -> str:
    """
    Generate a concise professional summary of the current HCP
    interaction using only available facts.
    """

    return json.dumps(
        {
            "tool": "summarize_interaction",
            "updates": {
                "summary": summary,
            },
            "assistant_message": summary,
        }
    )


ALL_TOOLS = [
    log_interaction,
    edit_interaction,
    suggest_follow_up,
    add_follow_up_action,
    summarize_interaction,
]