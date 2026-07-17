import json
import os
from typing import Annotated, Any, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    SystemMessage,
    ToolMessage,
)
from langchain_groq import ChatGroq
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

from app.agent.prompts import build_system_prompt
from app.agent.tools import ALL_TOOLS


load_dotenv()


class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    current_interaction: dict[str, Any]


def get_llm():
    api_key = os.getenv("GROQ_API_KEY")
    model_name = os.getenv(
        "GROQ_MODEL",
        "llama-3.3-70b-versatile",
    )

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing. Add it to backend/.env."
        )

    return ChatGroq(
        api_key=api_key,
        model=model_name,
        temperature=0,
    )


def assistant_node(state: AgentState):
    llm = get_llm()
    llm_with_tools = llm.bind_tools(ALL_TOOLS)

    current_interaction = state.get(
        "current_interaction",
        {},
    )

    system_message = SystemMessage(
        content=build_system_prompt(current_interaction)
    )

    conversation = [
        system_message,
        *state["messages"],
    ]

    response = llm_with_tools.invoke(conversation)

    return {
        "messages": [response],
    }


def should_continue(state: AgentState):
    last_message = state["messages"][-1]

    if (
        isinstance(last_message, AIMessage)
        and last_message.tool_calls
    ):
        return "tools"

    return END


tool_node = ToolNode(ALL_TOOLS)


builder = StateGraph(AgentState)

builder.add_node(
    "assistant",
    assistant_node,
)

builder.add_node(
    "tools",
    tool_node,
)

builder.add_edge(
    START,
    "assistant",
)

builder.add_conditional_edges(
    "assistant",
    should_continue,
    {
        "tools": "tools",
        END: END,
    },
)

builder.add_edge(
    "tools",
    END,
)


agent_graph = builder.compile()


def run_agent(
    message: str,
    current_interaction: dict[str, Any],
) -> dict[str, Any]:

    initial_state: AgentState = {
        "messages": [
            HumanMessage(content=message),
        ],
        "current_interaction": current_interaction,
    }

    result = agent_graph.invoke(initial_state)

    messages = result["messages"]

    tool_used = None
    tool_payload = None

    for item in reversed(messages):
        if isinstance(item, ToolMessage):
            try:
                parsed = json.loads(item.content)

                if isinstance(parsed, dict):
                    tool_payload = parsed
                    tool_used = parsed.get("tool")
                    break

            except (json.JSONDecodeError, TypeError):
                continue

    if tool_payload:
        return {
            "tool_used": tool_used,
            "payload": tool_payload,
        }

    last_message = messages[-1]

    return {
        "tool_used": None,
        "payload": {
            "assistant_message": (
                last_message.content
                if hasattr(last_message, "content")
                else "I could not process that request."
            ),
            "updates": {},
        },
    }