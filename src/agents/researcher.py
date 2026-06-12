"""Researcher agent: gather context and key facts for each plan step."""
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

PROMPT = """You are a research agent. For the task and plan below, produce concise
research notes: key facts, commands, gotchas, and best practices the writer will need.

Task: {task}

Plan:
{plan}

{feedback_section}

Research notes:"""


def research_step(task: str, plan: list[str], feedback: str = "") -> str:
    feedback_section = (
        f"The previous draft was rejected with this feedback — address it:\n{feedback}"
        if feedback else ""
    )
    response = llm.invoke(PROMPT.format(
        task=task,
        plan="\n".join(f"- {s}" for s in plan),
        feedback_section=feedback_section,
    ))
    return response.content
