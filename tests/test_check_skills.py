import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_skills as cs  # noqa: E402

GOOD = """---
name: demo
description: Does a demo thing. Use when someone asks for a demonstration.
---

# Demo

## What this produces
x
## Ground rules
x
## Inputs
x
## Method
x
## Output
x
## Quality bar
x
## Common failures
x
## Sources
- [A source](https://example.com)
"""


def make_skill(root: Path, name="demo", text=GOOD, template=True):
    d = root / "skills" / name
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text(text.replace("name: demo", f"name: {name}"))
    if template:
        (d / "template.md").write_text("# T\n")
    return d


def test_parse_frontmatter_folded():
    text = "---\nname: a\ndescription: >\n  first line\n  second line\n---\nbody"
    assert cs.parse_frontmatter(text) == {"name": "a", "description": "first line second line"}


def test_good_skill_passes(tmp_path):
    assert cs.check_skill(make_skill(tmp_path)) == []


def test_wrong_name_and_missing_template(tmp_path):
    d = make_skill(tmp_path, template=False)
    (d / "SKILL.md").write_text(GOOD.replace("name: demo", "name: other"))
    errors = cs.check_skill(d)
    assert any("frontmatter name" in e for e in errors)
    assert any("template.md" in e for e in errors)


def test_headings_out_of_order(tmp_path):
    text = GOOD.replace("## Method\nx\n## Output", "## Output\nx\n## Method")
    assert any("headings" in e for e in cs.check_skill(make_skill(tmp_path, text=text)))


def test_too_long(tmp_path):
    text = GOOD + "\n" * 300
    assert any("lines" in e for e in cs.check_skill(make_skill(tmp_path, text=text)))


def test_sources_need_a_link(tmp_path):
    text = GOOD.replace("- [A source](https://example.com)", "- A book")
    assert any("Sources" in e for e in cs.check_skill(make_skill(tmp_path, text=text)))


def test_broken_relative_link(tmp_path):
    (tmp_path / "README.md").write_text("[ok](README.md) [bad](nope.md) [web](https://x.org)")
    assert cs.check_links(tmp_path) == ["README.md: broken link nope.md"]


def test_em_dash_flagged_except_in_quotes(tmp_path):
    (tmp_path / "README.md").write_text("fine line\nbad \u2014 line\n> quoted \u2014 title\n")
    assert cs.check_em_dashes(tmp_path) == ["README.md:2: em dash"]


def write_case(root, name, prompt_meta="max_turns: 8\nallowed_tools: [Read, Glob, Grep, Skill]",
               grader="type: llm\nweight: 3"):
    case = root / "evals" / name
    (case / "graders").mkdir(parents=True)
    (case / "prompt.md").write_text(f"---\n{prompt_meta}\n---\nDo it.\n")
    (case / "graders" / "g.md").write_text(f"---\n{grader}\n---\nCriteria.\n")


def test_eval_cases_required_and_valid(tmp_path):
    write_case(tmp_path, "demo-happy")
    write_case(tmp_path, "demo-trap", grader="type: regex\nweight: 1")
    errors = cs.check_evals(tmp_path, ["demo"])
    assert errors == ["evals/demo-trap/g.md: regex needs pattern"]


def test_missing_eval_case(tmp_path):
    write_case(tmp_path, "demo-happy")
    assert cs.check_evals(tmp_path, ["demo"]) == ["evals: missing demo-trap/prompt.md"]


def test_eval_tools_must_be_read_only(tmp_path):
    write_case(tmp_path, "demo-happy", prompt_meta="max_turns: 8\nallowed_tools: [Write]")
    write_case(tmp_path, "demo-trap")
    assert any("allowed_tools" in e for e in cs.check_evals(tmp_path, ["demo"]))


def test_prompt_must_not_name_a_skill(tmp_path):
    write_case(tmp_path, "demo-happy")
    write_case(tmp_path, "demo-trap")
    prompt = tmp_path / "evals" / "demo-happy" / "prompt.md"
    prompt.write_text(prompt.read_text().replace("Do it.", "Use the demo skill. Do it."))
    assert any("must not name a skill" in e for e in cs.check_evals(tmp_path, ["demo"]))


def test_skill_grader_needs_input_match(tmp_path):
    write_case(tmp_path, "demo-happy", grader="type: tool_used\ntool: Skill\nweight: 1")
    write_case(tmp_path, "demo-trap")
    assert any("input_match" in e for e in cs.check_evals(tmp_path, ["demo"]))


def test_main_reports_missing_skills(tmp_path, capsys):
    make_skill(tmp_path)
    assert cs.main([], root=tmp_path) == 1
    assert "missing skill: pr-faq" in capsys.readouterr().out


def test_raw_model_output_is_exempt_from_style(tmp_path):
    raw = tmp_path / "examples" / "demo" / "raw"
    raw.mkdir(parents=True)
    (raw / "01.md").write_text("unedited \u2014 output\n")
    assert cs.check_em_dashes(tmp_path) == []
