"""Planner agent: decompose a task into ordered steps."""
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

PROMPT = """You are a planning agent. Break the following task into 3-5 concrete,
ordered steps. Return ONLY the steps, one per line, no numbering.

Task: {task}"""


def plan_task(task: str) -> list[str]:
    response = llm.invoke(PROMPT.format(task=task))
    steps = [line.strip("-• ").strip() for line in response.content.splitlines() if line.strip()]
    return steps
