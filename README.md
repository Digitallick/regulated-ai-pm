# regulated-ai-pm

> Status: this repo is stable and no longer receives new features. Active development continues in a private successor project.

Product management skills for shipping AI features in regulated products, as a Claude Code plugin. Seven skills take a feature from customer interviews to a launch decision, each grounded in a published method and each tested with its own evals.

[![CI](https://github.com/Digitallick/regulated-ai-pm/actions/workflows/ci.yml/badge.svg)](https://github.com/Digitallick/regulated-ai-pm/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-blueviolet)

## Why

In a regulated product, the hard questions about an AI feature are rarely about the model. They are about evidence (is the need real?), oversight (who checks the output, and when?), failure (what does the user see when it is wrong?) and records (can we show a supervisor what happened?). Most PM templates leave those sections out. These skills make them the core of the work.

## What it produces

From the worked example, the launch review for a fictional AI feature that drafts client emails at a broker-dealer:

> **NO-GO**
>
> Seven launch-blocking items are not met. The ones that decide it:
> - The eval gate failed on promissory or forward-looking language: 2 failures in 120, against a threshold of 0.
> - Nobody has decided whether prompts must be retained as records.
> - Data and IP policy is not approved, and it is blocking: customer notes would leave the firm while the vendor contract still allows 30-day prompt retention.
> - Compliance sign-off is conditional.
> - The launch status and the brief describe different products. The brief is one branch with notes only. The launch status is two branches with an account-id check, which implies account data reaches the model.
>
> The 2026-11-03 start does not change this.

([full review](examples/beacon/06-launch-readiness.md), excerpt shortened)

## The lifecycle

```mermaid
flowchart LR
  A[Interview notes] --> B[discovery-synthesis]
  B --> C[pr-faq]
  C --> D[ai-feature-brief]
  D --> E[eval-plan]
  E --> F[pre-mortem]
  F --> G[launch-readiness]
  G --> H[stakeholder-update]
```

Each skill writes one artifact to `product/<feature>/` and reads the ones before it.

| Skill | Produces | Grounded in |
|---|---|---|
| `discovery-synthesis` | Job stories, pains, evidence strength, opportunity solution tree | Teresa Torres (opportunity solution trees), Alan Klement (job stories), Rob Fitzpatrick (The Mom Test) |
| `pr-faq` | Press release and FAQ written before building, with an outcome gate | Amazon Working Backwards (Bryar and Carr) |
| `ai-feature-brief` | The brief: 11-star exercise, interaction design, failure modes, guardrails, cost, rollout | Microsoft HAX guidelines, Google PAIR Guidebook, NIST AI RMF, Airbnb's 11-star exercise |
| `eval-plan` | Error analysis, harm-weighted thresholds, golden set, graders, judge alignment, release gates | Hamel Husain and Shreya Shankar on evals, Anthropic's evaluation guide |
| `pre-mortem` | Failure stories sorted into tigers, paper tigers and elephants, with triage | Gary Klein (HBR 2007), Shreyas Doshi |
| `launch-readiness` | Go / no-go review with evidence for every item | Google SRE launch practice, NIST AI RMF |
| `stakeholder-update` | One-page executive update, bottom line first | BLUF, Amazon narrative memos |

## Principles built into every skill

- **No invented evidence.** Quotes, numbers and counts come from your inputs. Anything else is marked as an assumption. Illustrative quotes are labelled.
- **Outcome before AI.** An AI feature has to move a named business goal and beat its cost and the other bets competing for the same team. If the goal is missing, the skill stops and asks.
- **Harm sets the bar.** Quality thresholds depend on what an error costs. A feature that can mislead a retail investor does not ship on an average accuracy number.
- **Guardrails are mechanisms with owners:** security, intellectual property, data policy, regulatory compliance and trust.
- **Humans where the stakes are high,** with a named role, a trigger and a time budget, including when an AI can take actions.
- **Plain writing.** Conclusion first, one page where it matters.

## Install

In Claude Code:

```
/plugin marketplace add Digitallick/regulated-ai-pm
/plugin install regulated-ai-pm@regulated-ai-pm
```

Then ask for what you need, for example:

```
Use the pr-faq skill for an assistant that drafts client follow-up emails.
Discovery is in product/beacon/01-discovery.md.
```

## Worked example

Beacon is a fictional assistant in a broker-dealer's CRM that drafts client follow-up emails for advisors. Starting from six interview notes, a company context and a launch status ([inputs](examples/beacon/00-inputs/)), each skill ran once, in order:

1. [Discovery synthesis](examples/beacon/01-discovery.md): the strongest need is advisors' uncertainty about what they may say, not writing speed.
2. [PR-FAQ](examples/beacon/02-pr-faq.md)
3. [AI feature brief](examples/beacon/03-brief.md)
4. [Eval plan](examples/beacon/04-eval-plan.md), with an attestor policy export
5. [Pre-mortem](examples/beacon/05-pre-mortem.md)
6. [Launch readiness](examples/beacon/06-launch-readiness.md): NO-GO
7. [Executive update](examples/beacon/07-exec-update.md)

[How it was made and what was edited](examples/beacon/EDITS.md): one run per skill, with later hand edits recorded there. Unedited copies of the first generation are in `raw/`.

## Evals

Cases live in `evals/` and run with `claude plugin eval` against the same model with no plugin. Prompts are written the way a PM would ask. They do not name the skill.

- **Happy path:** realistic inputs, one binary judge per quality criterion.
- **Trap:** a planted problem the skill must catch, such as a "validated" pattern that rests on two leading interviews, a request to launch on a single 90% accuracy target, a launch with an untested rollback, or a request to leave a known risk out of an executive update.
- **Regression and should-not-invoke:** one case for each miss in the first measured run, plus a few adjacent requests that should not fire a skill. Those cases are pending a rerun.

| Judge checks | With plugin | Without |
|---|---|---|
| General quality criteria (what any strong document should do) | 86% | 43% |
| Kit conventions (the kit's own labels and frameworks) | 82% | 6% |
| Planted problem caught (trap cases) | 14 of 14 | 6 of 14 |

The table is the 2026-09-30 run: Claude Sonnet 5.5 as agent and judge, 2 runs per case per arm, 14 cases. It is not a score for the rewritten prompts. Those cases are pending rerun at 3 trials. The general-criteria row is the fair comparison; the conventions row mostly shows the skills being followed, since a model without them cannot know the kit's labels. On the traps, reading the baseline outputs shows it also handled the absent compliance reviewer in the pre-mortem case (8 of 14 by that reading), but without the kit's triage labels, so the grader scored it a miss. Without the plugin, the same model built an eval plan around a single 90% accuracy bar for an unreviewed, customer-facing feature instead of rejecting it, and wrote a full press release for a request with no customer problem or business goal. Details, per-skill results, what the plugin still misses, the rerun command and the caveats are in [evals/RESULTS.md](evals/RESULTS.md).

## Development

```bash
python -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
.venv/bin/pytest -q
.venv/bin/python scripts/check_skills.py            # structure, links, style
.venv/bin/python scripts/check_skills.py --external # also check external links
claude plugin validate --strict .
```

## Limitations

- The regulatory material covers US wealth management only and is a starting map, not legal advice. Confirm with counsel.
- The skills structure judgement; they do not replace it. Their output is a draft for a team to challenge.
- Model-graded evals are noisy. Results are reported with the number of runs. The judge agreed with a blind second-model review on 16 of 20 sampled decisions; a human-labelled check is still to come.

## Acknowledgements

Methods: Teresa Torres, Alan Klement, Rob Fitzpatrick, Colin Bryar and Bill Carr, Microsoft Research (HAX), Google PAIR, NIST, Hamel Husain and Shreya Shankar, Anthropic, Gary Klein, Shreyas Doshi, Google SRE. Links are in each skill's Sources section.

The structure of this repo learned from open-source skill collections: [phuryn/pm-skills](https://github.com/phuryn/pm-skills), [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins), [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills), [hamelsmu/evals-skills](https://github.com/hamelsmu/evals-skills) and [RefoundAI/lenny-skills](https://github.com/RefoundAI/lenny-skills). No content was copied from them.

Related: [attestor](https://github.com/Digitallick/attestor) runs the deterministic compliance checks that the eval plan can export.

## License

MIT
