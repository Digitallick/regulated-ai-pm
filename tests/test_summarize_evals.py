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


def test_other_case_kinds_stay_out_of_the_headline():
    data = {"cases": [
        {"name": "pr-faq-trap", "arms": {"with": [run(1)], "without": [run(0)]}},
        {"name": "pr-faq-negative", "arms": {"with": [run(1)], "without": [run(1)]}},
    ]}
    out = se.summarize(data)
    assert "| Trap cases (judgement) | 1.00 | 0.00 | +1.00 |" in out
    assert "| Other (negative) | 1.00 | 1.00 | +0.00 |" in out
    assert "| pr-faq | negative | 1.00 | 1.00 | +0.00 | 1 + 1 |" in out


def g(name, passed, scored=True):
    return {"name": name, "passed": passed, "scored": scored}


SPLIT = {"cases": [
    {"name": "x-happy", "arms": {
        "with": [{"score": 1, "graders": [g("criterion-1", True), g("criterion-2", True), g("format", True)]}],
        "without": [{"score": 0, "graders": [g("criterion-1", True), g("criterion-2", False), g("format", False)]}]}},
    {"name": "x-trap", "arms": {
        "with": [{"score": 1, "graders": [g("catch", True)]}],
        "without": [{"score": 0, "graders": [g("catch", False)]}]}},
]}


def test_criterion_split_and_catch_rate():
    out = se.split_tables(SPLIT, conventions={"x-happy/criterion-2"})
    assert "| General criteria | 1/1 (100%) | 1/1 (100%) |" in out
    assert "| Kit conventions | 1/1 (100%) | 0/1 (0%) |" in out
    assert "| Trap caught (judge only, no format credit) | 1/1 (100%) | 0/1 (0%) |" in out
