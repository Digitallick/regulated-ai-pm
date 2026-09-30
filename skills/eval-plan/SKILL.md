---
name: eval-plan
description: Write the evaluation plan for an AI feature, starting from error analysis, with a failure taxonomy, harm-weighted thresholds, a golden set, grader choices, judge alignment, online monitoring, cost and latency budgets and release gates. Use before building or launching an AI feature, when someone proposes a single accuracy target, or when a team cannot say how they will know the feature works.
---

# Eval plan

## What this produces

A plan for how the team will know the feature works, keep working and fail safely: what "good" means per user job, how failures are found and counted, which bar each failure must clear, how outputs are graded, and which gates a release must pass. Fourth artifact in the chain: `04-eval-plan.md`.

## Ground rules

- Use only evidence the user gave you. Quotes, numbers, counts and dates come from the inputs. Mark anything else `[ASSUMPTION]` or list it under open questions. Never invent a customer quote or a metric.
- Start from the customer outcome and the business goal. The AI is how, not why.
- For regulated products, name obligations that might apply and mark them "confirm with counsel". This is not legal advice.
- Artifacts live in `product/<feature-slug>/`. Read `03-brief.md` (and earlier files) there if they exist and say which ones you used. If you can write files, save this one as `product/<feature-slug>/04-eval-plan.md`.
- End your turn with the complete document as your final message, even if you also saved it. Do not follow it with a separate closing message.
- Write plainly: conclusion first, short sentences, no filler, no emoji.

## Inputs

**Works best with:** the brief (especially the failure table and success metrics) and a sample of real or realistic outputs or traces.

**Also useful:** usage volume, who can label, current tooling, budget for evaluation.

**Starting from nothing:** ask what the feature does, who uses it and what a harmful output looks like. With those, draft the plan and mark the gaps.

Anything the request already contains counts as given; do not ask for it again.

**Example request:** "Write the eval plan for Beacon from product/beacon/03-brief.md. We have about 200 anonymised past follow-up emails we can use."

## Method

1. **Define quality in product terms.** For each user job, write what a good output does for that user. Avoid generic words like "helpful" or "accurate" unless you say what they mean here.
2. **Plan error analysis first, before any metric.** Collect about 100 real or realistic traces (fewer for a first pass on a brand-new feature, but say so). Read each one, mark pass or fail, and write a short note on what went wrong. Group the notes into failure categories (use `references/failure-taxonomy.md` as a prompt, not a checklist) and count them. Evaluators get written for failures you observe, not failures you imagine.
3. **Rate each failure by harm.** Use four levels:
   - S1 cosmetic (style, minor wording);
   - S2 degraded (user has to fix it, some time lost);
   - S3 serious (misleads the user or the customer, costly to catch);
   - S4 unacceptable (regulatory breach, customer harm, personal data exposed).
4. **Set thresholds by harm, not one average.** Starting defaults, to be adjusted with the team and compliance:
   - S4: zero tolerance in the golden set, plus a mechanism (a check, a block, a human gate) in production. Never averaged in with other failures.
   - S3: at or below an agreed rate with human review in the flow until the rate is proven.
   - S2 and S1: tracked, with a target that improves over time.
   Reject any proposal that sets one accuracy number (for example "90% is fine") for a feature that can cause S3 or S4 harm, and say why.
5. **Design the golden set.** Size, how it covers user segments, edge cases and adversarial inputs, who labels and how disagreements are settled, how it is versioned, and how often it is refreshed from production.
6. **Choose a grader per failure.** Prefer code checks (format, forbidden terms, presence of a disclosure, personal data patterns). Use an LLM judge only for judgement calls, with binary pass or fail criteria. Use human review for S4 categories and for sampling.
7. **Align any LLM judge with humans** before trusting it (`references/judge-alignment.md`): labelled sample, held-out set, true positive and true negative rates, iterate the judge prompt, re-check after changes.
8. **Online evaluation and monitoring.** Production signals (edits before send, rejections, complaints, flags), sampling for human review, drift checks, and alerts with owners.
9. **Cost and latency budgets** per call, and what happens when they are exceeded.
10. **Release gates.** Offline gate (golden set results against thresholds), a shadow or pilot stage, a canary with a rollback trigger, and who signs off.
11. **Tooling hand-off.** Where citation grounding, personal data or required disclosures apply, include an `attestor.yaml` snippet (`references/attestor-export.md`) so the deterministic checks run in CI and in production.
12. Run the quality bar silently, fix what fails, then return the document. Do not include the checklist in the document.

## Output

Use `template.md`. Required sections: Summary, Quality definition, Error analysis plan, Failure taxonomy and harm, Thresholds, Golden set, Graders, Judge alignment, Online monitoring, Cost and latency, Release gates, Tooling, Open questions.

## Quality bar

- [ ] Error analysis comes before metrics, with a trace count and who reads them.
- [ ] Every failure category has a harm level.
- [ ] S4 failures have zero tolerance and a production mechanism; no S3 or S4 failure is folded into an average.
- [ ] A proposed single accuracy bar for a high-harm feature has been rejected with reasons.
- [ ] Each grader is matched to a failure and justified.
- [ ] Any LLM judge has an alignment plan with a labelled sample.
- [ ] Release gates include a rollback trigger and a named signer.
- [ ] Numbers not in the inputs are marked `[ASSUMPTION]`.

## Common failures

- Starting with a dashboard of generic metrics before anyone has read outputs.
- One accuracy target for everything.
- Trusting an LLM judge that nobody has checked against human labels.
- A golden set built once and never refreshed.
- No plan for what happens after launch.

## Sources

- Hamel Husain and Shreya Shankar, [LLM evals: everything you need to know](https://hamel.dev/blog/posts/evals-faq/), on error analysis first and binary judges
- Anthropic, [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
- NIST, [AI Risk Management Framework 1.0](https://www.nist.gov/itl/ai-risk-management-framework), Measure and Manage functions
