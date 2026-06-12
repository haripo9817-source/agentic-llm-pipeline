"""Reviewer agent: score the draft and produce actionable feedback."""
import json
import re

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

PROMPT = """You are a strict quality reviewer. Score this draft 1-10 for the task
and give specific, actionable feedback.

Respond ONLY with JSON: {{"score": <int>, "feedback": "<string>"}}

Task: {task}

Draft:
{draft}"""


def review_draft(task: str, draft: str) -> tuple[int, str]:
    response = llm.invoke(PROMPT.format(task=task, draft=draft))
    text = response.content
    match = re.search(r"\{.*\}", text, re.DOTALL)
    try:
        data = json.loads(match.group(0))
        return int(data["score"]), str(data["feedback"])
    except (AttributeError, json.JSONDecodeError, KeyError, ValueError):
        return 5, "Could not parse review; please improve clarity and completeness."
