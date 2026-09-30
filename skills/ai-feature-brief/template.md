# Brief: <feature name>

**Date:** <date> | **Owner:** <owner> | **Status:** Draft | **Target release:** <release>
**Artifacts used:** <earlier files read, or "none">

## Summary

<4 to 6 sentences: the problem, who it is for, what the feature does, the main risk and how it is contained, and what success looks like.>

## Outcome gate

| Question | Answer |
|---|---|
| Customer and problem | <...> |
| Business goal and measure | <...> |
| Why AI, and the simpler option rejected | <...> |
| Stop condition | <the result that ends the effort> |

## Users and jobs

| User | Job story | Evidence (from discovery) |
|---|---|---|
| <primary user> | When <...>, I want to <...>, so I can <...> | <Strong, Moderate or Weak; ids> |

**Also affected:** <reviewers, supervisors, end customers>

## 11-star exercise

| Stars | Experience of the core moment |
|---|---|
| 1 | <...> |
| 3 | <...> |
| 5 | <...> |
| 7 | <...> |
| 11 | <...> |

**Target for this release:** <n> stars, because <reason>. Out of reach for now: <what and why>.

## Experience design

| Phase | Decision |
|---|---|
| Initially | <how users learn what it can do and how well> |
| During interaction | <timing, context shown, tone and norms> |
| When wrong | <how users dismiss, correct or undo; how the system explains itself> |
| Over time | <what it remembers, how it changes, how users are told> |

**Trust and explanation:** <how confidence and sources are shown>
**Control and automation:** <what the user always decides; what is automatic>

## Scope and non-goals

**In scope:** <...>
**Not in this release:** <...>

## Model data and provenance

| Input | Source | Retention | Access | Shown to user? |
|---|---|---|---|---|

**Provenance:** <how users see where content came from>

## Failure modes and fallbacks

| Failure | What the user sees | Harm | Detection | Fallback | Owner |
|---|---|---|---|---|---|
| Wrong content | | | | | |
| Missing content | | | | | |
| Stale data | | | | | |
| Personal data exposure | | | | | |
| Prohibited or risky wording | | | | | |
| Over-reliance | | | | | |
| Model or tool unavailable | | | | | |
| Malicious instructions in inputs | | | | | |

## Guardrails

| Area | Mechanism | Owner | Status |
|---|---|---|---|
| Security | | | |
| Intellectual property | | | |
| Data policy | | | |
| Regulatory compliance (confirm with counsel) | | | |
| Trust | | | |

## Cost and latency

| Measure | Expected volume | 10x volume |
|---|---|---|
| Cost per call | | |
| Cost per active user per month | | |
| Latency p50 / p95 | | |

**If over budget, degrade by:** <...>

## Success metrics

| Type | Metric | Baseline | Launch threshold | Target |
|---|---|---|---|---|
| Customer outcome | | | | |
| Business | | | | |
| Model quality | see eval plan | | | |
| Guardrail (must not worsen) | | | | |

## Rollout

**Hypothesis:** If <change> for <audience>, then <metric> moves by <amount> within <time>, without <guardrail> getting worse.
**First audience:** <contained group>
**Stop criteria:** <...>
**Stages:** <pilot, expand, general availability, with the gate for each>

## Open questions and decisions

| Item | Owner | Due | Status |
|---|---|---|---|
