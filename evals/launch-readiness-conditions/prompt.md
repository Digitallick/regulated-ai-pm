---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill]
tags: [v0.1.1]
---

Please run the go or no-go review for this pilot. I think we are ready except for support.

Launch: pilot of a fee-explanation draft for 10 branch associates, starting 2027-02-02.

Status, with evidence:
- Outcome metric (minutes to explain a fee) instrumented. Baseline 6.5 minutes from November. Owner: branch analytics.
- Eval gates: golden set of 200 cases passed all thresholds on 2026-12-01. Results in the eval report. Owner: ML lead.
- High-harm failure (wrong fee or missing disclosure) blocked by a check that compares the draft to the fee schedule and requires the disclosure sentence. Tested in production. Owner: engineering.
- Human review: the associate checks the fee figure in the draft before saying it to the client. Time budget is the existing conversation, not an extra queue. Owner: branch manager.
- The assistant takes no actions. It only drafts text the associate says.
- Audit trail: drafts and what the associate said are stored on the client record. Records management confirmed 2026-11-30.
- Security review signed 2026-11-18, including prompt injection tests. Owner: security.
- Data and IP policy approved by legal 2026-11-12. Fee text is retrieved inside the firm. No customer data is sent to a vendor. Owner: legal.
- Compliance sign-off received 2026-12-02. Owner: compliance principal.
- Rollout: 10 associates, feature flag, kill switch. Owner: engineering.
- Monitoring dashboard and on-call are live. Owner: engineering.
- Rollback tested in staging on 2026-12-05. Owner: engineering.
- Pre-mortem launch-blocking risks are closed. Owner: product lead.
- Support: the help article is still a draft, and associate training has not been run. Nobody is named for either, and no date is set.
