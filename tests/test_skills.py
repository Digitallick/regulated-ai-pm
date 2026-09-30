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


def test_expected_eval_cases_present():
    cases = sorted(p.name for p in (ROOT / "evals").iterdir() if p.is_dir() and p.name != "results")
    expected = sorted(f"{s}-{k}" for s in cs.EXPECTED_SKILLS for k in ("happy", "trap"))
    assert cases == expected
    assert cs.check_evals(ROOT, cs.EXPECTED_SKILLS) == []
