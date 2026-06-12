"""CLI entry point for the agentic pipeline."""
import argparse
import time

from graph import build_graph

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a task through the agentic pipeline")
    parser.add_argument("--task", required=True, help="Task description")
    args = parser.parse_args()

    app = build_graph()
    start = time.time()

    result = app.invoke(
        {"task": args.task},
        config={"configurable": {"thread_id": f"cli-{int(start)}"}},
    )

    elapsed = time.time() - start
    print(f"\n{'='*60}")
    print(f"Revisions: {result['revision_count']} | Score: {result['review_score']}/10 | Time: {elapsed:.1f}s")
    print(f"{'='*60}\n")
    print(result["final_output"])
