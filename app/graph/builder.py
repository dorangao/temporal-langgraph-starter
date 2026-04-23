from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from app.graph.nodes import call_model_node, should_continue
from app.graph.state import AgentState


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("call_model", call_model_node)
    graph.add_edge(START, "call_model")
    graph.add_conditional_edges(
        "call_model",
        should_continue,
        {
            "call_model": "call_model",
            "end": END,
        },
    )
    return graph.compile()
