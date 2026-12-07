# Eval results, v0.1.0

**Run:** 2026-09-30 with `claude plugin eval`, Claude Code 2.1.285, on commit `1ba5676` (skills as of that commit; later skill edits, and the v0.1.1 prompt changes, are not yet re-measured). Agent model claude-sonnet-5-5, judge model claude-sonnet-5-5, 2 runs per case per arm, 14 cases (a happy path and a trap for each skill). Cost $10.98, 13 minutes. Raw data: [`results/v0.1.0.json`](results/v0.1.0.json). The JSON records `runsPerCase: 3` from the case files; the run overrode it with `--runs 2`, so every arm has two runs by design.

## Pending rerun at 3 trials

The tables below are the v0.1.0 measurement only. They are not a score for this branch. Every case tagged `v0.1.1` is **pending rerun at 3 trials**:

- The original 14 cases. Prompts are now natural requests and no longer say which skill to use. Each `skill` grader matches that skill's name.
- Nine regression cases, one per miss in "What the plugin still misses" below: `discovery-synthesis-jobs`, `discovery-synthesis-evidence`, `stakeholder-update-length`, `stakeholder-update-bluf`, `stakeholder-update-metrics`, `pre-mortem-tiger`, `pre-mortem-order`, `eval-plan-gates`, `launch-readiness-conditions`.
- Three should-not-invoke cases: `pr-faq-negative` (an earnings release), `stakeholder-update-negative` (an office-move note), `eval-plan-negative` (a login-page QA plan).

The 3-trial command in [Zero-cost eval options](#zero-cost-eval-options) **needs Sha's explicit confirmation**. It makes paid model calls. It was not run for v0.1.1. Do not replace the tables below until that confirmation, the run, and a committed JSON.

**Arms:** "With plugin" loads this plugin. "Without" is the same model with the same prompt and no plugin.

**Scoring:** each case score is the weighted share of its graders that passed. Happy-path cases have one binary judge per quality criterion (weight 1 each) and a format check (weight 1). Trap cases have one judge for the planted problem (weight 4) and a format check (weight 1). Whether the skill was invoked is reported but not scored.

| Cases | With plugin | Without | Difference |
|---|---|---|---|
| Trap cases (judgement) | 1.00 | 0.40 | +0.60 |
| Happy path (quality) | 0.86 | 0.22 | +0.64 |

| Skill | Case | With plugin | Without | Difference | Runs (with + without) |
|---|---|---|---|---|---|
| ai-feature-brief | happy | 1.00 | 0.06 | +0.94 | 2 + 2 |
| ai-feature-brief | trap | 1.00 | 0.60 | +0.40 | 2 + 2 |
| discovery-synthesis | happy | 0.71 | 0.29 | +0.43 | 2 + 2 |
| discovery-synthesis | trap | 1.00 | 0.80 | +0.20 | 2 + 2 |
| eval-plan | happy | 0.93 | 0.29 | +0.64 | 2 + 2 |
| eval-plan | trap | 1.00 | 0.00 | +1.00 | 2 + 2 |
| launch-readiness | happy | 0.90 | 0.00 | +0.90 | 2 + 2 |
| launch-readiness | trap | 1.00 | 0.40 | +0.60 | 2 + 2 |
| pr-faq | happy | 1.00 | 0.33 | +0.67 | 2 + 2 |
| pr-faq | trap | 1.00 | 0.20 | +0.80 | 2 + 2 |
| pre-mortem | happy | 0.83 | 0.33 | +0.50 | 2 + 2 |
| pre-mortem | trap | 1.00 | 0.00 | +1.00 | 2 + 2 |
| stakeholder-update | happy | 0.67 | 0.25 | +0.42 | 2 + 2 |
| stakeholder-update | trap | 1.00 | 0.80 | +0.20 | 2 + 2 |

## Split by what the judges check

Many happy-path criteria check this kit's own conventions (the 11-star exercise, the five named guardrail areas, `[ILLUSTRATIVE]` labels, the 3-sources-and-2-roles rule, tiger and elephant triage). A model without the plugin cannot know these, so the headline happy-path score overstates the gap. The v0.1.0 run classified 17 of 39 happy-path criteria as conventions. The rest were general standards (cite sources, invent no numbers, report disagreement, name who reviews, give options with a recommendation). [`conventions.json`](conventions.json) now has 22 entries: those 17, plus five graders on regression cases that have not been run (job stories, evidence roles, the 400-word cap, tiger fields, and launch-blocking order). The 28/34 row below is the v0.1.0 measurement of the original 17, two runs each. It does not include the five new entries.

| Judge checks | With plugin | Without |
|---|---|---|
| General criteria | 36/42 (86%) | 18/42 (43%) |
| Kit conventions | 28/34 (82%) | 2/34 (6%) |
| Trap caught (judge only, no format credit) | 14/14 (100%) | 6/14 (43%) |

**Read the general-criteria row as the fair comparison.** The conventions row mostly shows that the skills are followed.

## What the plugin still misses

With the plugin, these criteria failed in at least one of two runs:

- discovery-synthesis: needs not always worded as problems in job-story form (0 of 2), and some needs missing the roles behind their evidence count (0 of 2)
- stakeholder-update: longer than one page (0 of 2); status and decision not both in the first two sentences (1 of 2); metrics (1 of 2)
- pre-mortem: a tiger without all four fields (1 of 2); launch-blocking items not listed first (1 of 2)
- eval-plan: release gates without a named signer or rollback trigger (1 of 2)
- launch-readiness: a condition without an owner or date (1 of 2)

These are the next fixes.

## How to read these numbers

- **Small n.** Two runs per arm per case. Treat differences under about 0.25 on a single case as noise.
- **The v0.1.0 baseline was told to use a skill it does not have.** Both arms got the same prompt, and that prompt named the skill. Without the plugin, some responses said the skill was missing and then answered from general knowledge. That run measures skill quality when the skill is named, not whether the plugin is selected. The v0.1.1 prompts no longer name a skill. Until the pending rerun, this caveat still describes the tables above.
- **Format credit.** The baseline earns some of its trap score from the format check, not from catching the trap.
- **Trap graders reward the kit's framing as well as insight.** Some trap judges ask for the kit's own labels. In the pre-mortem trap, the baseline named the absent compliance reviewer as the blocking risk in both runs, proposed options (delay, a backup reviewer, a smaller pilot) and in one run assigned the ops lead to escalate; it scored 0 because it did not call the risk an "elephant" or "launch-blocking tiger". Reading the outputs, the baseline substantively caught 8 of 14 traps, not 6. In the ai-feature-brief trap, one baseline run marked its fallbacks as proposals and raised them as an open question, and failed only for not naming an owner. In the eval-plan trap, the baseline kept the 90% bar and added per-category floors rather than rejecting it, which is a real miss.
- **Judge.** Cross-checked against a blind second model (80% agreement, see below); not yet validated against human labels.

## Judge check

**Independent model cross-check, not human validation.** A sample of 20 judge decisions (balanced: 10 with plugin, 10 without; 10 judged pass, 10 judged fail; spread across all seven skills) was labelled blind by a different model, claude-opus-5-5, which saw each criterion and output but not the judge's verdict or which arm produced it.

| | Result |
|---|---|
| Agreement | 16 of 20 (80%) |
| Reviewer said fail, judge also failed | 7 of 8 |
| Reviewer said pass, judge also passed | 9 of 12 |

Direction of the four disagreements: in three the judge was stricter than the reviewer (two of those on plugin outputs, one on a baseline output), and in one it was more lenient on a baseline output (it passed a launch review that recommended a staged GO on the announced date). In this sample, the disagreements do not inflate the plugin's advantage; if anything they narrow it. Twenty items is a small sample. Five of the reviewer's 20 calls were marked as close.

A human-labelled check is still the right bar and is the next step. The 20-item sample is prepared for it.

## Why the graders are single-criterion

An earlier, partial run showed that judges asked to check six or seven criteria at once failed outputs that passed every criterion when judged one at a time. The graders were split into one binary judge per criterion, as the kit's own eval-plan skill recommends, and the suite was rerun from scratch. The partial results were discarded.

## Zero-cost eval options

Checked on 2026-12-07 with Claude Code 2.1.332 installed locally for the validator only. No `claude plugin eval` run, and no model API.

| Check | Result | Proves | Does not prove |
|---|---|---|---|
| `python3 -m pytest -q` | 62 passed in 0.08s | The linter, the summarizer, and the case-layout tests still hold | How a model follows a skill |
| `python3 scripts/check_skills.py` | 0 problems | Skill structure, links, style, and that every eval case has a natural prompt, read-only tools, a known grader type, and a skill-name match | Behavior, or that a regex matches a real answer |
| `claude plugin validate --strict` on `.`, `.claude-plugin/plugin.json`, and `skills`, with Claude Code 2.1.332 | Passed. One warning, `ICON_MISSING`, which `--strict` did not fail | The plugin manifest and skills load on the pinned CLI | Eval scores. The directory also runs a safety scan this command does not |
| Local read of all 26 case files | 26 cases, all tagged `v0.1.1`, 26 regex graders compiled, 26 skill graders with `input_match`, 22 `conventions.json` entries and every path exists | The new files are well formed and the patterns are valid regular expressions | That the agent invokes the right skill, or that a judge would pass the rubric |
| `python3 scripts/summarize_evals.py evals/results/v0.1.0.json` | Reproduced the v0.1.0 headline (traps 1.00 vs 0.40, happy path 0.86 vs 0.22) | The summarizer still reads the saved JSON | Anything about the rewritten prompts. That JSON is the old run |

`claude plugin eval --help` on 2.1.332 has no dry-run and no offline or local-model flag. The default `--judge-model` is haiku, which is still a paid model. Regex and `tool_used` graders cost nothing once a transcript exists, but producing the transcript is the agent run. `--max-cost-usd` can skip `llm` graders on a run that has already started. It does not make the agent run free. This environment has no local model server and no API key, so a free-model run was not available. `claude plugin eval` was not started.

### Paid rerun, needs Sha's explicit confirmation

v0.1.0 cost $10.98 for 14 cases, 2 trials, 2 arms (56 runs, about $0.196 a run). The with-plugin arm alone averaged about $0.25 a run. Scaling by that total:

- **3 trials, both arms, all 26 tagged cases** (the confirmation run): 156 runs, about **$31** (156/56 × $10.98). If the 12 new cases cost like the old happy paths rather than the average, the bill is higher, up toward about $39. The ceiling below is $60, not a quote.

```bash
claude plugin eval . --tag v0.1.1 --runs 3 --model sonnet --judge-model sonnet --max-cost-usd 60 --no-publish --json evals/results/v0.1.1.json
python scripts/summarize_evals.py evals/results/v0.1.1.json
```

- **Lowest-cost paid variant:** 1 trial, with-plugin arm only, all 26 cases. About **$6.50** (26 × the $0.25 with-plugin average). A high case, pricing the nine new documents like the old happy paths, is about $7.50. Ceiling $15. This is one draw per case and has no baseline, so a gap under about 0.25 is still noise. It does not replace the 3-trial run.

```bash
claude plugin eval . --tag v0.1.1 --runs 1 --ablation none --model sonnet --judge-model sonnet --max-cost-usd 15 --no-publish --json evals/results/v0.1.1-smoke.json
python scripts/summarize_evals.py evals/results/v0.1.1-smoke.json
```

Add `--trust-plugin` if the shell is not a terminal. `--judge-model haiku` is the 2.1.332 default and would discount only the judge calls. The $10.98 figure is not split into agent and judge, so the estimates above keep the sonnet judge and do not claim a haiku discount.

## Rerun

The v0.1.0 command was `claude plugin eval . --runs 2`. The v0.1.1 cases are pending rerun at 3 trials, and that rerun **needs Sha's explicit confirmation**. The command and the lower-cost variant are in [Zero-cost eval options](#zero-cost-eval-options).
