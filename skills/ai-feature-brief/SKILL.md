---
name: ai-feature-brief
description: Write the product brief (PRD) for an AI feature, covering the outcome gate, an 11-star experience exercise, human-AI interaction design, failure modes and fallbacks, guardrails, cost and latency, metrics and rollout. Use when a feature moves from idea to build, when engineering needs a spec, or when a brief needs its AI and compliance sections filled in.
---

# AI feature brief

## What this produces

The brief a team builds from: what the feature is for, how people will use it, how it fails and what happens then, which guardrails apply, what it may cost, how success is measured, and how it rolls out. Third artifact in the chain: `03-brief.md`.

## Ground rules

- Use only evidence the user gave you. Quotes, numbers, counts and dates come from the inputs. Mark anything else `[ASSUMPTION]` or list it under open questions. Never invent a customer quote or a metric.
- Start from the customer outcome and the business goal. The AI is how, not why.
- For regulated products, name obligations that might apply and mark them "confirm with counsel". This is not legal advice.
- Artifacts live in `product/<feature-slug>/`. Read `01-discovery.md` and `02-pr-faq.md` there if they exist and say which ones you used. If you can write files, save this one as `product/<feature-slug>/03-brief.md`.
- End your turn with the complete document as your final message, even if you also saved it. Do not follow it with a separate closing message.
- Write plainly: conclusion first, short sentences, no filler, no emoji.

## Inputs

**Works best with:** the discovery synthesis and the PR-FAQ, plus the product and data context (where the feature lives, what data it can see).

**Also useful:** architecture constraints, model options, volume estimates, the regulatory setting (industry, jurisdiction, firm type).

**Starting from nothing:** ask for the customer problem, the business goal and where the feature lives in the product. With those three, draft the brief and mark every gap.

Anything the request already contains counts as given; do not ask for it again. When failure or fallback information is missing, do not invent agreed behaviour: propose options labelled `[PROPOSED]` and list the decision as open.

**Example request:** "Write the brief for Beacon using product/beacon/. The firm is a US broker-dealer; drafts go to retail clients by email."

## Method

1. **Read what exists.** Pull the outcome, needs and evidence from discovery and the answers from the PR-FAQ. Name the files used.
2. **Outcome gate.** Customer problem, business goal and measure, why AI and which simpler option was rejected, and the stop condition. Reuse the PR-FAQ's gate if it exists and flag anything that changed.
3. **Users and jobs.** Primary and secondary users, the job stories they bring, and who else is affected (reviewers, supervisors, the end customer).
4. **11-star exercise** for the core moment. Describe the experience at 1, 3, 5, 7 and 11 stars, where 11 is absurdly good. Pick the target for this release (usually 5 to 7) and say why the higher stars are out of reach now.
5. **Experience design.** Walk the four interaction phases in `references/hax-checklist.md` (initially, during interaction, when wrong, over time) and answer the trust, explanation and control questions in `references/pair-questions.md`. Record decisions, not just the questions.
6. **Scope and non-goals.** What this release does not do, stated as plainly as what it does.
7. **Model, data and provenance.** Inputs the model sees, where each comes from, retention, who can access prompts and outputs, and how users can see where content came from. Prefer showing source material over paraphrase when trust depends on it.
8. **Failure modes and fallbacks.** Fill the table in the template. Cover at least: wrong content, missing content, stale data, personal data exposure, prohibited or risky wording, over-reliance (users stop checking), model or tool unavailable, and malicious instructions hidden in inputs. For each: what the user sees, the harm (low, medium, high), how it is detected, the fallback, and the owner.
9. **Guardrails.** Work through the five areas in `references/guardrails.md`: security, intellectual property, data policy, regulatory compliance, trust. For regulated products use `references/regulatory-map.md`.
10. **Cost and latency budget.** Cost per call, per active user per month, and at ten times expected volume; latency targets at p50 and p95; what degrades first if the budget is exceeded.
11. **Success metrics.** Customer outcome metrics, business metrics, model quality with launch and target thresholds (detailed in the eval plan), and guardrail metrics that must not get worse.
12. **Rollout and experiment design.** A hypothesis, a contained first audience, success and stop criteria, and the stages to general availability.
13. **Open questions and decisions.** Each with an owner and a date.
14. Run the quality bar silently, fix what fails, then return the document. Do not include the checklist in the document.

## Output

Use `template.md`. Required sections: Summary, Outcome gate, Users and jobs, 11-star exercise, Experience design, Scope and non-goals, Model data and provenance, Failure modes and fallbacks, Guardrails, Cost and latency, Success metrics, Rollout, Open questions and decisions.

## Quality bar

- [ ] The outcome gate is complete, or its gaps are the first open questions.
- [ ] The 11-star exercise ends with a chosen target and a reason.
- [ ] Every HAX phase has at least one design decision.
- [ ] The failure table has all eight minimum rows, each with a fallback or a `[PROPOSED]` option and an owner.
- [ ] All five guardrail areas are addressed; regulatory items say "confirm with counsel".
- [ ] Cost is estimated at expected volume and at ten times, or marked `[ASSUMPTION]` with the inputs needed.
- [ ] Quality metrics point to the eval plan for thresholds rather than inventing a single accuracy number.
- [ ] Rollout has a stop criterion.
- [ ] Nothing in the brief contradicts the PR-FAQ without saying so.

## Common failures

- A brief that describes the model and not the user's experience of it.
- Only the happy path: no answer for what the user sees when the AI is wrong.
- "Human in the loop" with no named role, trigger or time budget.
- A single accuracy target standing in for quality.
- Guardrails listed as intentions rather than mechanisms with owners.
- Cost left for later.

## Sources

- Microsoft Research, Guidelines for Human-AI Interaction (Amershi et al., CHI 2019) and the [HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/)
- Google PAIR, [People + AI Guidebook](https://pair.withgoogle.com/guidebook-v2/)
- NIST, [AI Risk Management Framework 1.0](https://www.nist.gov/itl/ai-risk-management-framework) (2023)
- Airbnb's 11-star experience exercise, as described by Brian Chesky and summarised by Ken Norton: [Building products at Airbnb](https://www.bringthedonuts.com/essays/building-products-at-airbnb/)
- FINRA, [Regulatory Notice 24-09](https://www.finra.org/rules-guidance/notices/24-09) on generative AI
