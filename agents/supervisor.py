from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.retrieval_agent import ask_video
from agents.summary_agent import summarize_timeline

import json


class AgentState(TypedDict):
    question: str
    answer: str


def router(state: AgentState):

    question = state["question"].lower()

    if any(word in question for word in [
        "summary",
        "summarize",
        "overview",
        "activity"
    ]):
        return "summary"

    return "retrieval"


def retrieval_node(state: AgentState):

    answer = ask_video(state["question"])

    return {
        "answer": answer
    }


def summary_node(state: AgentState):

    with open("timelines/timeline.json", "r") as file:
        timeline = json.load(file)

    answer = summarize_timeline(timeline)

    return {
        "answer": answer
    }


graph = StateGraph(AgentState)

graph.add_node("retrieval", retrieval_node)
graph.add_node("summary", summary_node)

graph.set_conditional_entry_point(
    router,
    {
        "retrieval": "retrieval",
        "summary": "summary"
    }
)

graph.add_edge("retrieval", END)
graph.add_edge("summary", END)

app = graph.compile()