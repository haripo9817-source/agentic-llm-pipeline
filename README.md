# Agentic LLM Pipeline

Multi-agent workflow orchestration using **LangGraph** — autonomous agents that plan, research, write, and review with full state management and human-in-the-loop checkpoints. Deployed on Kubernetes for production-grade LLM operations.

---

## How it works

```
                 ┌──────────────┐
   task ────────▶│   Planner     │  breaks task into steps
                 └──────┬───────┘
                        ▼
                 ┌──────────────┐
            ┌───▶│  Researcher   │  gathers context per step
            │    └──────┬───────┘
            │           ▼
            │    ┌──────────────┐
            │    │   Writer      │  drafts output
            │    └──────┬───────┘
            │           ▼
            │    ┌──────────────┐
            └────│   Reviewer    │  approves or sends back
       revision  └──────┬───────┘
                        ▼
                  final output
```

The **Reviewer** agent scores each draft. If the score is below threshold, the workflow loops back to the Researcher with specific feedback — up to a configurable max number of revisions. This self-correction loop is what makes the pipeline *agentic* rather than a simple chain.

## Features

- **LangGraph state machine** — typed state, conditional edges, cycle support
- **Four specialized agents** — Planner, Researcher, Writer, Reviewer with distinct prompts
- **Self-correction loop** — Reviewer feedback drives automatic revisions
- **Checkpointing** — resumable workflows with LangGraph's memory saver
- **Observability** — every agent step logged with token counts and latency
- **Kubernetes deployment** — containerized FastAPI service wrapping the graph

## Quick start

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your-key

# Run a task through the pipeline
python src/run_pipeline.py --task "Write a runbook for diagnosing high CPU on a Kubernetes node"

# Or run as an API
uvicorn src.api:app --port 8000
curl -X POST localhost:8000/run -d '{"task": "..."}'
```

## Project structure

```
agentic-llm-pipeline/
├── src/
│   ├── graph.py            # LangGraph workflow definition
│   ├── agents/
│   │   ├── planner.py      # Task decomposition agent
│   │   ├── researcher.py   # Context gathering agent
│   │   ├── writer.py       # Draft generation agent
│   │   └── reviewer.py     # Quality gate agent
│   ├── run_pipeline.py     # CLI entry point
│   └── api.py              # FastAPI wrapper
├── k8s/deployment.yaml
├── Dockerfile
└── requirements.txt
```

## Tech stack

`Python` `LangGraph` `LangChain` `GPT-4` `FastAPI` `Docker` `Kubernetes` `MLflow`

## Author

**Hari Haran Polina** — Data Scientist · GenAI Engineer · Atlanta, GA
