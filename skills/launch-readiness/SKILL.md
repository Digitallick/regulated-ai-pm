---
name: launch-readiness
description: Run a go or no-go launch review for an AI feature, checking outcome instrumentation, eval gates, human oversight, agent oversight, audit trail, security, data and IP policy, regulatory sign-off, staged rollout, monitoring and a tested rollback. Use before a pilot, a wider rollout or general availability.
---

# Launch readiness

## What this produces

A launch review with a status, evidence and owner for every item, and a verdict: GO, GO WITH CONDITIONS, or NO-GO. Sixth artifact in the chain: `06-launch-readiness.md`.

## Ground rules

- Use only evidence the user gave you. Quotes, numbers, counts and dates come from the inputs. Mark anything else `[ASSUMPTION]` or list it under open questions. Never invent a customer quote or a metric.
- Start from the customer outcome and the business goal. The AI is how, not why.
- For regulated products, name obligations that might apply and mark them "confirm with counsel". This is not legal advice.
- Artifacts live in `product/<feature-slug>/`. Read the brief, eval plan and pre-mortem there if they exist and say which ones you used. If you can write files, save this one as `product/<feature-slug>/06-launch-readiness.md`.
- End your turn with the complete document as your final message, even if you also saved it. Do not follow it with a separate closing message.
- Write plainly: conclusion first, short sentences, no filler, no emoji.

## Inputs

**Works best with:** the brief, the eval plan with its latest results, the pre-mortem, and the current status of each workstream.

**Also useful:** security and compliance sign-offs, runbooks, support readiness.

**Starting from nothing:** ask what is launching, to whom, and the status of the items below. Mark every item without evidence as "not met".

Anything the request already contains counts as given; do not ask for it again. An item counts as met only when there is evidence: a link, a result, a sign-off or a named person's confirmation in the inputs. "Planned" or "in progress" is not met.

**Example request:** "Launch review for Beacon's pilot with two branches. Status notes are in examples/beacon/00-inputs/launch-status.md; the other artifacts are in product/beacon/."

## Method

1. **Scope the launch.** What, to whom, when, and at what stage (pilot, expansion, general availability).
2. **Check every item below.** For each: status (met, not met, or not applicable with a reason), evidence, owner. Items marked (B) are launch-blocking.
   - Outcome metrics instrumented, with a baseline (B)
   - Eval gates from the eval plan met, with results attached (B)
   - Every high-harm (S4) failure has a production mechanism (B)
   - Human review: named role, trigger and time budget for each review point (B)
   - Agent oversight: if the AI can take or trigger actions, every action has limits and approval, and actions are logged (B when actions exist)
   - Audit trail: prompts, outputs, edits and approvals retained as required (B in regulated settings)
   - Security review complete, including adversarial testing (B)
   - Data and IP policy approved, including vendor terms (B when customer data leaves the firm)
   - Regulatory and compliance sign-off (confirm with counsel) (B in regulated settings)
   - Staged rollout plan with a contained first audience and a kill switch (B)
   - Monitoring and alerting live, with an on-call owner (B)
   - Rollback tested end to end, not just documented (B)
   - Launch-blocking risks from the pre-mortem resolved (B)
   - Support team trained, user communications and help content ready
3. **Decide the verdict.**
   - Any launch-blocking item not met: **NO-GO**. No exceptions, including when leadership has already announced a date.
   - All launch-blocking items met, some other items open: **GO WITH CONDITIONS**, each condition with an owner and a date.
   - Everything met: **GO**.
4. **Write the decision record:** verdict, reasons, conditions, who decided, and when it will be reviewed again.
5. Run the quality bar silently, fix what fails, then return the document. Do not include the checklist in the document.

## Output

Use `template.md`. Required sections: Verdict, Launch scope, Checklist, Conditions, Decision record.

## Quality bar

- [ ] Every checklist item has a status, evidence and an owner.
- [ ] Nothing is marked met without evidence from the inputs.
- [ ] Any unmet launch-blocking item forces NO-GO.
- [ ] An untested rollback is not met.
- [ ] Conditions have owners and dates.

## Common failures

- Marking items met because they are planned.
- A GO decided by the calendar rather than the evidence.
- A rollback that exists only in a document.
- Human review with no time budget, so reviewers become a bottleneck or a rubber stamp.

## Sources

- Google, [Reliable product launches at scale](https://sre.google/sre-book/reliable-product-launches/), Site Reliability Engineering book, on launch checklists
- NIST, [AI Risk Management Framework 1.0](https://www.nist.gov/itl/ai-risk-management-framework), Govern and Manage functions
- Microsoft Research, [Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/), for the when-wrong and over-time checks
