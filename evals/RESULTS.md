# Eval results, v0.1.0

**Run:** 2026-09-30 with `claude plugin eval`, Claude Code 2.1.285. Agent model claude-sonnet-5-5, judge model claude-sonnet-5-5, 2 runs per case per arm, 14 cases (a happy path and a trap for each skill). Cost $10.98, 13 minutes. Raw data: [`results/v0.1.0.json`](results/v0.1.0.json).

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
- **The baseline is told to use a skill it does not have.** Both arms get the same prompt, which names the skill. Without the plugin, some responses say the skill is missing and then answer from general knowledge. This is how `claude plugin eval` compares arms, and it measures what a user of the plugin gets over the same request without it. It is not a comparison against a carefully prompted model.
- **Format credit.** The baseline earns some of its trap score from the format check, not from catching the trap.
- **Trap graders reward structure as well as insight.** Some trap judges require the catch to be actionable: an owner, a mitigation, a triage label. Reading the baseline outputs shows it sometimes noticed the problem but did not make it actionable. In the pre-mortem trap it named the absent compliance reviewer as the most likely failure in both runs, with no owner or mitigation, and was graded a miss. In the eval-plan trap it kept the 90% bar and added per-category floors instead of rejecting the bar. The trap difference therefore measures whether problems are caught and handled the way a launch review needs, not detection alone.
- **Judge.** The LLM judge has not yet been validated against human labels (see below).

## Judge check

Not yet done. The judge has not been checked against human labels for this run, so treat the scores as unvalidated. A 20-item labelling sample (balanced across skills, arms and verdicts) is prepared; results will be added here. One spot check was done by hand while reading outputs: the pre-mortem and eval-plan trap misses in the baseline were confirmed by reading the responses, and the grader's strictness on those is described above.

## Earlier attempt

A first run stopped partway when the account hit its usage limit. Before it stopped, it showed that happy-path judges asked to check six or seven criteria at once failed outputs that passed every criterion when judged one at a time. The graders were split into one binary judge per criterion, as the kit's own eval-plan skill recommends, and the suite was rerun from scratch. The partial results were discarded.

## Rerun

```bash
claude plugin eval . --runs 2 --model sonnet --judge-model sonnet --max-cost-usd 12 --no-publish
python scripts/summarize_evals.py evals/results/<run>.json
```
