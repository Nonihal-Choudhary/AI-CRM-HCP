from typing import TypedDict

from langgraph.graph import StateGraph, END

from tools.summary_tool import summary_tool
from tools.followup_tool import followup_tool


class AgentState(TypedDict):
    user_input: str
    action: str
    result: str


def router(state: AgentState):

    text = state["user_input"].lower()

    if "summary" in text:
        state["action"] = "summary"

    elif "follow" in text:
        state["action"] = "followup"

    elif "log" in text:
        state["action"] = "log"

    elif "edit" in text:
        state["action"] = "edit"

    elif "search" in text:
        state["action"] = "search"

    else:
        state["action"] = "summary"

    return state


def execute(state: AgentState):

    if state["action"] == "summary":

        state["result"] = summary_tool(
            state["user_input"]
        )

    elif state["action"] == "followup":

        state["result"] = followup_tool(
            state["user_input"]
        )

    elif state["action"] == "log":

        state["result"] = "Log Interaction Tool Triggered"

    elif state["action"] == "edit":

        state["result"] = "Edit Interaction Tool Triggered"

    elif state["action"] == "search":

        state["result"] = "Search HCP Tool Triggered"

    return state


graph = StateGraph(AgentState)

graph.add_node("router", router)
graph.add_node("execute", execute)

graph.set_entry_point("router")

graph.add_edge("router", "execute")
graph.add_edge("execute", END)

crm_agent = graph.compile()