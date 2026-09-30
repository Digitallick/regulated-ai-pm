# Eval plan: <feature name>

**Date:** <date> | **Owner:** <owner> | **Status:** Draft
**Artifacts used:** <earlier files read, or "none">

## Summary

<3 to 5 sentences: what good means, the highest-harm failures and how they are contained, and the release gate.>

## Quality definition

| User job | A good output... | A bad output... |
|---|---|---|

## Error analysis plan

- **Traces:** <number, source, sampling method>
- **Readers:** <who reads and labels, how long it takes>
- **Process:** pass or fail per trace, short note, group into categories, count
- **Repeat when:** <model change, prompt change, new segment, incident>

## Failure taxonomy and harm

| Category | Example | Harm (S1 to S4) | Observed count (after analysis) |
|---|---|---|---|

## Thresholds

| Category | Harm | Offline threshold | Production mechanism |
|---|---|---|---|
| <S4 category> | S4 | 0 in golden set | <block, check or human gate> |
| <S3 category> | S3 | <= <rate> | <human review until proven> |

**Rejected:** <any single-number proposal and why>

## Golden set

- **Size and coverage:** <segments, edge cases, adversarial cases>
- **Labelling:** <who, guidelines, how disagreements are settled>
- **Versioning and refresh:** <cadence, source of new cases>

## Graders

| Failure category | Grader (code, LLM judge, human) | Why |
|---|---|---|

## Judge alignment

- **Labelled sample:** <size, who labels>
- **Held-out check:** true positive rate <target>, true negative rate <target>
- **Re-check when:** <judge prompt or model changes>

## Online monitoring

| Signal | Threshold | Alert owner |
|---|---|---|

**Human sampling:** <rate and reviewer>

## Cost and latency

| Measure | Budget | If exceeded |
|---|---|---|

## Release gates

| Gate | Pass condition | Signer |
|---|---|---|
| Offline | | |
| Pilot or shadow | | |
| Canary | rollback trigger: <...> | |
| General availability | | |

## Tooling

<attestor.yaml snippet, or "not applicable">

## Open questions

- <question> (owner)
