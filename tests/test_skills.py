import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_skills as cs  # noqa: E402

SKILLS = ROOT / "skills"


def skill_text(name: str) -> str:
    return (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("name", cs.EXPECTED_SKILLS)
def test_skill_passes_linter(name):
    assert cs.check_skill(SKILLS / name) == []


@pytest.mark.parametrize("name", cs.EXPECTED_SKILLS)
def test_every_skill_documents_empty_start(name):
    inputs = skill_text(name).split("## Inputs", 1)[1].split("## Method", 1)[0]
    assert "Starting from nothing" in inputs
    assert "Example request" in inputs


@pytest.mark.parametrize("name", cs.EXPECTED_SKILLS)
def test_every_skill_mentions_prior_artifacts(name):
    assert "product/<feature-slug>/" in skill_text(name)


@pytest.mark.parametrize("name", cs.EXPECTED_SKILLS)
def test_every_skill_ends_with_the_document(name):
    assert "final message" in skill_text(name)


@pytest.mark.parametrize("name", cs.EXPECTED_SKILLS)
def test_quote_slots_are_labelled(name):
    template = (SKILLS / name / "template.md").read_text(encoding="utf-8")
    for line in template.splitlines():
        if re.search(r'"<[^>]*quote[^>]*>"', line, re.IGNORECASE):
            assert "[ILLUSTRATIVE]" in line or "verbatim" in line.lower(), line


REGRESSION_CASES = [
    "discovery-synthesis-jobs",
    "discovery-synthesis-evidence",
    "stakeholder-update-length",
    "stakeholder-update-bluf",
    "stakeholder-update-metrics",
    "pre-mortem-tiger",
    "pre-mortem-order",
    "eval-plan-gates",
    "launch-readiness-conditions",
]
NEGATIVE_CASES = [
    "pr-faq-negative",
    "stakeholder-update-negative",
    "eval-plan-negative",
]


def test_expected_eval_cases_present():
    cases = sorted(p.name for p in (ROOT / "evals").iterdir() if p.is_dir() and p.name != "results")
    required = sorted(f"{s}-{k}" for s in cs.EXPECTED_SKILLS for k in ("happy", "trap"))
    assert set(required) <= set(cases)
    assert set(REGRESSION_CASES + NEGATIVE_CASES) <= set(cases)
    assert cases == sorted(required + REGRESSION_CASES + NEGATIVE_CASES)
    assert cs.check_evals(ROOT, cs.EXPECTED_SKILLS) == []


def test_results_pending_rerun_command():
    text = (ROOT / "evals" / "RESULTS.md").read_text(encoding="utf-8")
    assert "pending rerun at 3 trials" in text
    assert "claude plugin eval . --tag v0.1.1 --runs 3" in text


def read(name, file="SKILL.md"):
    return (SKILLS / name / file).read_text(encoding="utf-8")


def test_premortem_elephants_have_mitigation_and_signal():
    table = read("pre-mortem", "template.md").split("## Elephants", 1)[1].split("##", 1)[0]
    assert "Mitigation" in table and "Signal" in table


def test_data_policy_blocks_when_customer_data_leaves_the_firm():
    assert "B when customer data leaves the firm" in read("launch-readiness")
    assert "Yes if customer data leaves the firm" in read("launch-readiness", "template.md")


def test_exec_update_has_a_word_cap():
    assert "400 words" in read("stakeholder-update")


@pytest.mark.parametrize("name", ["launch-readiness", "stakeholder-update"])
def test_templates_have_open_questions(name):
    assert "## Open questions" in read(name, "template.md")


def test_prfaq_template_asks_how_to_get_help():
    assert "How do I get help?" in read("pr-faq", "template.md")
