"""LangGraph multi-agent workflow: Planner -> Researcher -> Writer -> Reviewer (with revision loop)."""
import operator
from typing import Annotated, TypedDict

from langgraph.graph import END, StateGraph
from langgraph.checkpoint.memory import MemorySaver

from agents.planner import plan_task
from agents.researcher import research_step
from agents.writer import write_draft
from agents.reviewer import review_draft

MAX_REVISIONS = 3
APPROVAL_THRESHOLD = 7  # reviewer score out of 10


class PipelineState(TypedDict):
    task: str
    plan: list[str]
    research_notes: Annotated[list[str], operator.add]
    draft: str
    review_score: int
    review_feedback: str
    revision_count: int
    final_output: str


def planner_node(state: PipelineState) -> dict:
    plan = plan_task(state["task"])
    return {"plan": plan, "revision_count": 0}


def researcher_node(state: PipelineState) -> dict:
    feedback = state.get("review_feedback", "")
    notes = research_step(state["task"], state["plan"], feedback)
    return {"research_notes": [notes]}


def writer_node(state: PipelineState) -> dict:
    draft = write_draft(
        task=state["task"],
        plan=state["plan"],
        notes="\n".join(state["research_notes"]),
        previous_draft=state.get("draft", ""),
        feedback=state.get("review_feedback", ""),
    )
    return {"draft": draft}


def reviewer_node(state: PipelineState) -> dict:
    score, feedback = review_draft(state["task"], state["draft"])
    return {
        "review_score": score,
        "review_feedback": feedback,
        "revision_count": state["revision_count"] + 1,
    }


def should_revise(state: PipelineState) -> str:
    """Conditional edge: approve, revise, or give up after max revisions."""
    if state["review_score"] >= APPROVAL_THRESHOLD:
        return "approve"
    if state["revision_count"] >= MAX_REVISIONS:
        return "approve"  # ship best effort after max attempts
    return "revise"


def finalize_node(state: PipelineState) -> dict:
    return {"final_output": state["draft"]}


def build_graph():
    graph = StateGraph(PipelineState)

    graph.add_node("planner", planner_node)
    graph.add_node("researcher", researcher_node)
    graph.add_node("writer", writer_node)
    graph.add_node("reviewer", reviewer_node)
    graph.add_node("finalize", finalize_node)

    graph.set_entry_point("planner")
    graph.add_edge("planner", "researcher")
    graph.add_edge("researcher", "writer")
    graph.add_edge("writer", "reviewer")
    graph.add_conditional_edges(
        "reviewer",
        should_revise,
        {"revise": "researcher", "approve": "finalize"},
    )
    graph.add_edge("finalize", END)

    return graph.compile(checkpointer=MemorySaver())


if __name__ == "__main__":
    app = build_graph()
    result = app.invoke(
        {"task": "Write a runbook for diagnosing high CPU on a Kubernetes node"},
        config={"configurable": {"thread_id": "demo-1"}},
    )
    print(f"Revisions: {result['revision_count']}, Final score: {result['review_score']}/10\n")
    print(result["final_output"])
