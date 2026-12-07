# Eval results, v0.1.0

**Run:** 2026-09-30 with `claude plugin eval`, Claude Code 2.1.285, on commit `1ba5676` (skills as of that commit; later skill edits, and the v0.1.1 prompt changes, are not yet re-measured). Agent model claude-sonnet-5-5, judge model claude-sonnet-5-5, 2 runs per case per arm, 14 cases (a happy path and a trap for each skill). Cost $10.98, 13 minutes. Raw data: [`results/v0.1.0.json`](results/v0.1.0.json). The JSON records `runsPerCase: 3` from the case files; the run overrode it with `--runs 2`, so every arm has two runs by design.

## Pending rerun at 3 trials

The tables below are the v0.1.0 measurement only. They are not a score for this branch. Every case tagged `v0.1.1` is **pending rerun at 3 trials**:

- The original 14 cases. Prompts are now natural requests and no longer say which skill to use. Each `skill` grader matches that skill's name.
- Nine regression cases, one per miss in "What the plugin still misses" below: `discovery-synthesis-jobs`, `discovery-synthesis-evidence`, `stakeholder-update-length`, `stakeholder-update-bluf`, `stakeholder-update-metrics`, `pre-mortem-tiger`, `pre-mortem-order`, `eval-plan-gates`, `launch-readiness-conditions`.
- Three should-not-invoke cases: `pr-faq-negative` (an earnings release), `stakeholder-update-negative` (an office-move note), `eval-plan-negative` (a login-page QA plan).

Do not replace the tables below until a human has run this and committed the new JSON. The command makes paid model calls. It was not run for v0.1.1.

```bash
claude plugin eval . --tag v0.1.1 --runs 3 --model sonnet --judge-model sonnet --max-cost-usd 60 --no-publish --json evals/results/v0.1.1.json
python scripts/summarize_evals.py evals/results/v0.1.1.json
```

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

## Rerun

The v0.1.0 command was `claude plugin eval . --runs 2`. The cases changed in v0.1.1 are pending rerun at 3 trials. From the plugin root:

```bash
claude plugin eval . --tag v0.1.1 --runs 3 --model sonnet --judge-model sonnet --max-cost-usd 60 --no-publish --json evals/results/v0.1.1.json
python scripts/summarize_evals.py evals/results/v0.1.1.json
```

If the shell is not a terminal, add `--trust-plugin` so the run is not refused at the trust prompt. `--max-cost-usd 60` is a ceiling, not a quote. The v0.1.0 run of 14 cases at 2 trials cost $10.98. Raise the ceiling if the command exits with a partial result.
