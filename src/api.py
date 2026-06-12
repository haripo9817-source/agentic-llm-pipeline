"""FastAPI wrapper around the agentic pipeline for Kubernetes deployment."""
import uuid

from fastapi import FastAPI
from pydantic import BaseModel

from graph import build_graph

app = FastAPI(title="Agentic LLM Pipeline")
graph = build_graph()


class RunRequest(BaseModel):
    task: str


@app.post("/run")
def run_task(req: RunRequest):
    thread_id = str(uuid.uuid4())
    result = graph.invoke(
        {"task": req.task},
        config={"configurable": {"thread_id": thread_id}},
    )
    return {
        "thread_id": thread_id,
        "output": result["final_output"],
        "revisions": result["revision_count"],
        "score": result["review_score"],
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
