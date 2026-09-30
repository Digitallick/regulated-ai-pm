"""Turn a `claude plugin eval --json` result into the markdown tables in evals/RESULTS.md.

Run: python scripts/summarize_evals.py evals/results/v0.1.0.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from statistics import mean


def scores(runs: list[dict]) -> list[float]:
    return [r["score"] for r in runs if not r.get("error")]


def errors(runs: list[dict]) -> int:
    return sum(1 for r in runs if r.get("error"))


def fmt(values: list[float]) -> str:
    return f"{mean(values):.2f}" if values else "n/a"


def summarize(data: dict) -> str:
    rows = []
    by_kind: dict[str, dict[str, list[float]]] = {"happy": {"with": [], "without": []},
                                                 "trap": {"with": [], "without": []}}
    for case in data["cases"]:
        skill, kind = case["name"].rsplit("-", 1)
        with_runs = case["arms"].get("with", [])
        without_runs = case["arms"].get("without", [])
        w, wo = scores(with_runs), scores(without_runs)
        by_kind[kind]["with"] += w
        by_kind[kind]["without"] += wo
        delta = f"{mean(w) - mean(wo):+.2f}" if w and wo else "n/a"
        failed = errors(with_runs) + errors(without_runs)
        rows.append(f"| {skill} | {kind} | {fmt(w)} | {fmt(wo)} | {delta} | "
                    f"{len(w)} + {len(wo)}{f' ({failed} errored)' if failed else ''} |")

    summary = ["| Cases | With plugin | Without | Difference |", "|---|---|---|---|"]
    for kind, label in (("trap", "Trap cases (judgement)"), ("happy", "Happy path (quality)")):
        w, wo = by_kind[kind]["with"], by_kind[kind]["without"]
        diff = f"{mean(w) - mean(wo):+.2f}" if w and wo else "n/a"
        summary.append(f"| {label} | {fmt(w)} | {fmt(wo)} | {diff} |")

    detail = ["| Skill | Case | With plugin | Without | Difference | Runs (with + without) |",
              "|---|---|---|---|---|---|", *rows]
    return "\n".join(summary) + "\n\n" + "\n".join(detail) + "\n"


def main(argv: list[str]) -> int:
    data = json.loads(Path(argv[0]).read_text())
    print(summarize(data))
    print(f"Cost: ${data['costUsd']:.2f} | Duration: {data['durationSeconds'] / 60:.0f} min | "
          f"Claude Code {data['claudeVersion']} | Started {data['startedAt'][:10]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
