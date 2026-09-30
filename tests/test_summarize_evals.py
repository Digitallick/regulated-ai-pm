import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import summarize_evals as se  # noqa: E402


def run(score, error=None):
    return {"score": score, "error": error}


DATA = {"cases": [
    {"name": "pr-faq-trap", "arms": {"with": [run(1), run(1)], "without": [run(0), run(0.5)]}},
    {"name": "pr-faq-happy", "arms": {"with": [run(0.8), run(0, "boom")], "without": [run(0.2)]}},
]}


def test_summary_rows_and_deltas():
    out = se.summarize(DATA)
    assert "| Trap cases (judgement) | 1.00 | 0.25 | +0.75 |" in out
    assert "| pr-faq | happy | 0.80 | 0.20 | +0.60 | 1 + 1 (1 errored) |" in out


def test_errored_runs_are_excluded_from_scores():
    assert se.scores([run(1), run(0, "x")]) == [1]
