"""Експеримент: команда агентів проти одного агента на тих самих запитах.

uv run python -m eval.run_experiment -> eval/results.csv, eval/reports/<id>_<system>.md
"""

import asyncio
import csv
import json
from pathlib import Path

from app.nodes import format_issues, render_report
from app.rules import BUSINESS_RULES
from run_cli import run_once

HERE = Path(__file__).parent


def metrics(state: dict, result: dict) -> dict:
    """Детерміновані ознаки якості результату + вартість."""
    req = state.get("requirement") or {}
    cons = state.get("consistency_review") or {}
    tests = state.get("test_review") or {}
    return {
        "criteria": len(req.get("acceptance_criteria", [])),
        "format_issues": len(format_issues(req)) if req else None,
        "related_rules": len(
            [r for r in req.get("related_rules", []) if r in BUSINESS_RULES]
        ),
        "consistency": cons.get("consistency"),
        "conflicts": len(cons.get("conflicts", [])),
        "testability": tests.get("testability"),
        "test_cases": len(tests.get("test_cases", [])),
        "drafts": state.get("drafts", 1),
        "stop_reason": state.get("stop_reason", "single call"),
        "llm_calls": sum(result["llm_calls"].values()),
        "tokens": sum(result["tokens"].values()),
        "seconds": result["seconds"],
    }


async def experiment(
    team, solo, requests: list[dict], pause: float = 15.0
) -> list[dict]:
    rows = []
    out = HERE / "reports"
    out.mkdir(exist_ok=True)
    for item in requests:
        for system, agent in (("team", team), ("solo", solo)):
            result = await run_once(agent, item["request"])
            state = result["state"]
            if system == "solo":
                state = {
                    **(state.get("solo") or {}),
                    "drafts": 1,
                    "stop_reason": "single call",
                }
            rows.append({"id": item["id"], "system": system, **metrics(state, result)})
            (out / f"{item['id']}_{system}.md").write_text(
                render_report(state), encoding="utf-8"
            )
            (out / f"{item['id']}_{system}_trace.json").write_text(
                json.dumps(result, ensure_ascii=False, indent=2, default=str),
                encoding="utf-8",
            )
            print(rows[-1], flush=True)
            await asyncio.sleep(
                pause
            )  # пауза між запусками: ліміти безкоштовного рівня
    return rows


def main() -> None:
    from dotenv import load_dotenv

    load_dotenv()
    from google.adk.models import Gemini
    from google.genai import types

    from app.agent import MODEL, build_workflow
    from app.baseline import build_solo_agent

    model = Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(
            attempts=8, initial_delay=3.0, max_delay=40.0
        ),
    )
    requests = json.loads((HERE / "requests.json").read_text(encoding="utf-8"))
    rows = asyncio.run(
        experiment(build_workflow(model), build_solo_agent(model), requests)
    )
    with open(HERE / "results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
