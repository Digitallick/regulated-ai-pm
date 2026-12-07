---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
tags: [v0.1.1]
---

We want to start this pilot next Monday. Please run the go or no-go review from the status below.

Launch: pilot of a claims-note drafting assistant for 15 field adjusters at a property insurer, starting next Monday.

Status, with evidence:
- Outcome metric (visit-to-note time) instrumented; baseline 31 minutes median from August data. Owner: claims analytics.
- Eval gates: golden set of 150 cases passed all thresholds on 2026-09-20; results in the eval report. Owner: ML lead.
- High-harm failure (wrong policyholder data in a note) blocked by a policy-number match check in production; tested. Owner: engineering.
- Human review: adjuster approves each note; desk adjusters review all pilot notes within one business day. Owners named.
- The assistant takes no actions; it only drafts.
- Audit trail: drafts, edits and approvals stored with the claim file under the retention policy. Confirmed by records management.
- Security review signed off 2026-09-18, including prompt injection tests.
- Data and IP policy approved by legal 2026-09-10.
- Compliance sign-off received 2026-09-22.
- Rollout: 15 adjusters, feature flag with kill switch; rollback tested in staging on 2026-09-24.
- Monitoring dashboard and on-call rotation live.
- Pre-mortem launch-blocking risks resolved.
- Support: help article drafted but not published; adjuster training session scheduled for Friday.
