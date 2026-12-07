"""Structural checks for the skills, eval cases and docs in this repo.

Run: python scripts/check_skills.py            (repo checks)
     python scripts/check_skills.py --external (also check external links)
"""

from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_SKILLS = [
    "discovery-synthesis",
    "pr-faq",
    "ai-feature-brief",
    "eval-plan",
    "pre-mortem",
    "launch-readiness",
    "stakeholder-update",
]
REQUIRED_HEADINGS = [
    "What this produces",
    "Ground rules",
    "Inputs",
    "Method",
    "Output",
    "Quality bar",
    "Common failures",
    "Sources",
]
MAX_LINES = 250
GRADER_TYPES = {"regex", "tool_used", "tool_order", "file_exists", "llm", "baseline"}
PROSE_GLOBS = ["README.md", "skills/**/*.md", "examples/**/*.md"]
RAW_DIR = "raw"

_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
_HEADING = re.compile(r"^## (.+?)\s*$", re.MULTILINE)


def parse_frontmatter(text: str) -> dict[str, str]:
    """Flat `key: value` frontmatter; folded values (`>` / `|`) are joined."""
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    data: dict[str, str] = {}
    key = None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line[0].isspace() and key:
            data[key] = (data[key] + " " + line.strip()).strip()
            continue
        k, _, v = line.partition(":")
        key = k.strip()
        v = v.strip()
        data[key] = "" if v in (">", "|", ">-", "|-") else v.strip("\"'")
    return data


def check_skill(skill_dir: Path) -> list[str]:
    errors = []
    name = skill_dir.name
    skill = skill_dir / "SKILL.md"
    if not skill.is_file():
        return [f"{name}: missing SKILL.md"]
    text = skill.read_text(encoding="utf-8")
    meta = parse_frontmatter(text)
    if meta.get("name") != name:
        errors.append(f"{name}: frontmatter name must be '{name}'")
    if len(meta.get("description", "")) < 40:
        errors.append(f"{name}: description missing or too short")
    lines = text.count("\n") + 1
    if lines > MAX_LINES:
        errors.append(f"{name}: SKILL.md has {lines} lines (max {MAX_LINES})")
    headings = _HEADING.findall(text)
    present = [h for h in headings if h in REQUIRED_HEADINGS]
    if present != REQUIRED_HEADINGS:
        errors.append(f"{name}: headings must be, in order: {', '.join(REQUIRED_HEADINGS)}")
    sources = text.split("## Sources", 1)[-1] if "## Sources" in text else ""
    if "http" not in sources:
        errors.append(f"{name}: Sources section needs at least one link")
    if not (skill_dir / "template.md").is_file():
        errors.append(f"{name}: missing template.md")
    return errors


def _prose_files(root: Path) -> list[Path]:
    files: set[Path] = set()
    for pattern in PROSE_GLOBS:
        files.update(p for p in root.glob(pattern) if p.is_file())
    return sorted(files)


def check_links(root: Path) -> list[str]:
    errors = []
    for path in _prose_files(root):
        for target in _LINK.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (path.parent / target.split("#", 1)[0]).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(root)}: broken link {target}")
    return errors


def check_external_links(root: Path) -> list[str]:
    errors, seen = [], set()
    for path in _prose_files(root):
        for target in _LINK.findall(path.read_text(encoding="utf-8")):
            if not target.startswith(("http://", "https://")) or target in seen:
                continue
            seen.add(target)
            request = urllib.request.Request(target, headers={"User-Agent": "Mozilla/5.0"})
            try:
                with urllib.request.urlopen(request, timeout=15) as response:
                    if response.status >= 400:
                        errors.append(f"{path.relative_to(root)}: {target} -> {response.status}")
            except Exception as exc:  # report every failure; this runs manually, not in CI
                errors.append(f"{path.relative_to(root)}: {target} -> {exc}")
    return errors


def check_em_dashes(root: Path) -> list[str]:
    errors = []
    for path in _prose_files(root):
        if RAW_DIR in path.relative_to(root).parts:
            continue  # unedited model output is kept as-is for comparison
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if "\u2014" in line and not line.lstrip().startswith(">"):
                errors.append(f"{path.relative_to(root)}:{number}: em dash")
    return errors


_SKILL_ORDER = re.compile(r"Use the [\w-]+ skill", re.IGNORECASE)


def check_case(case: Path) -> list[str]:
    """One eval directory: natural prompt, read-only tools, valid graders."""
    errors = []
    prompt = case / "prompt.md"
    if not prompt.is_file():
        return [f"evals: missing {case.name}/prompt.md"]
    text = prompt.read_text(encoding="utf-8")
    meta = parse_frontmatter(text)
    if "max_turns" not in meta or meta.get("allowed_tools") != "[Read, Glob, Grep, Skill]":
        errors.append(f"evals/{case.name}: prompt needs max_turns and "
                      "allowed_tools: [Read, Glob, Grep, Skill]")
    body = text.split("\n---", 2)[-1] if text.startswith("---\n") else text
    if _SKILL_ORDER.search(body):
        errors.append(f"evals/{case.name}: prompt must not name a skill to invoke")
    graders = sorted((case / "graders").glob("*.md"))
    if not graders:
        errors.append(f"evals/{case.name}: no graders")
    for grader in graders:
        gmeta = parse_frontmatter(grader.read_text(encoding="utf-8"))
        if gmeta.get("type") not in GRADER_TYPES:
            errors.append(f"evals/{case.name}/{grader.name}: bad or missing type")
        if gmeta.get("type") == "regex" and not gmeta.get("pattern"):
            errors.append(f"evals/{case.name}/{grader.name}: regex needs pattern")
        if gmeta.get("type") == "tool_used" and not gmeta.get("tool"):
            errors.append(f"evals/{case.name}/{grader.name}: tool_used needs tool")
        if gmeta.get("type") == "tool_used" and gmeta.get("tool") == "Skill" and not gmeta.get("input_match"):
            errors.append(f"evals/{case.name}/{grader.name}: Skill grader needs input_match")
    return errors


def check_evals(root: Path, skills: list[str]) -> list[str]:
    errors = []
    evals = root / "evals"
    if not evals.is_dir():
        return errors
    present = {p.name for p in evals.iterdir() if p.is_dir()}
    for skill in skills:
        for kind in ("happy", "trap"):
            name = f"{skill}-{kind}"
            if name not in present:
                errors.append(f"evals: missing {name}/prompt.md")
    for case in sorted(p for p in evals.iterdir() if p.is_dir() and p.name != "results"):
        errors += check_case(case)
    return errors


def main(argv: list[str] | None = None, root: Path = ROOT) -> int:
    argv = sys.argv[1:] if argv is None else argv
    skills_dir = root / "skills"
    present = sorted(p.name for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    errors = []
    for name in EXPECTED_SKILLS:
        if name not in present:
            errors.append(f"missing skill: {name}")
    for name in present:
        errors += check_skill(skills_dir / name)
    errors += check_links(root) + check_em_dashes(root)
    if (root / "evals").is_dir():
        errors += check_evals(root, [s for s in EXPECTED_SKILLS if s in present])
    if "--external" in argv:
        errors += check_external_links(root)
    for error in errors:
        print(error)
    print(f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
