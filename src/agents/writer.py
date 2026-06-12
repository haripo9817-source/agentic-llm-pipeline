"""Writer agent: produce the draft from plan + research notes."""
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

PROMPT = """You are a technical writer agent. Write the deliverable for this task
using the plan and research notes. Be specific and practical.

Task: {task}

Plan:
{plan}

Research notes:
{notes}

{revision_section}

Deliverable:"""


def write_draft(task: str, plan: list[str], notes: str,
                previous_draft: str = "", feedback: str = "") -> str:
    revision_section = ""
    if previous_draft and feedback:
        revision_section = (
            f"Previous draft (rejected):\n{previous_draft}\n\n"
            f"Reviewer feedback to address:\n{feedback}"
        )
    response = llm.invoke(PROMPT.format(
        task=task,
        plan="\n".join(f"- {s}" for s in plan),
        notes=notes,
        revision_section=revision_section,
    ))
    return response.content
