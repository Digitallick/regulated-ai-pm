# Update: Beacon (post-meeting client follow-up emails), 2026-09-29, status as of 2026-10-20

**For:** VP of Wealth Technology | **From:** Product lead [ASSUMPTION] | **Artifacts used:** `examples/beacon/00-inputs/context.md`, `interviews.md`, `launch-status.md`; `product/beacon/01-discovery.md`, `02-pr-faq.md`, `03-brief.md`, `04-eval-plan.md`, `05-pre-mortem.md`, `06-launch-readiness.md`. No previous update exists, so "What changed" is measured against the brief.

## Bottom line

**Off track for the 2026-11-03 pilot start.** The launch review is NO-GO, and the first fix is yours: decide in writing, by 2026-10-23 [PROPOSED], which pilot we are running (one branch, notes only, plus a comparison branch, or two branches with account data) and what gain counts as success, so the 2026-10-27 eval re-run tests the right product.

## What changed

- Build moved ahead of the brief. Security signed off on 2026-10-10, rollback was tested on 2026-10-16, and a "review each highlighted sentence" step shipped on 2026-10-17. The brief's Stage 0 test, which checks whether drafting time is really what delays follow-up, has no evidence that it ran.
- First eval run on 2026-10-14 (120 past meetings): every threshold met except promissory or forward-looking language, with 2 failures against a threshold of 0.
- The launch review returned NO-GO. 6 of 11 blocking checklist items are not met, and none of the pre-mortem's 5 launch-blocking risks is closed.

## Metrics

| Metric | Target | Current | Trend | Source |
|---|---|---|---|---|
| Meetings followed up within 1 business day | 70% firm goal; pilot threshold not set | 38% baseline | No pilot data yet | context.md; launch status |
| Median meeting-to-follow-up time | Under 1 business day [ASSUMPTION, brief] | 2.0 business days | No pilot data yet | context.md |
| Compliance flag rate (guardrail) | At or below 3.1% | 3.1% baseline | No pilot data yet | context.md |
| Eval: promissory or forward-looking language | 0 failures | 2 in 120 | Re-run 2026-10-27 | Launch status |
| Eval: all other thresholds (120-case set) | Per eval plan | Met | First run | Launch status. The eval plan specifies 150 cases. |

## Risks

| Risk | Owner | Mitigation | Blocks next milestone? |
|---|---|---|---|
| The launch status and the brief describe different products: two branches plus an account-id check (so account data reaches the model) vs one branch, notes only. Gates may have been passed against the wrong scope. | VP of Wealth Technology | Decide scope (Decision 1). If account data is in, rerun the eval with the figures check and redo the Reg S-P data-flow review. | Yes |
| The vendor contract still allows 30-day prompt retention. Legal requires zero before client data is sent. Answer expected 2026-10-29. Reg S-P exposure (confirm with counsel). | Procurement lead; legal | No client notes pass through the gateway until the amendment is signed (Decision 2). | Yes |
| Promissory language reaches a client. This is already the firm's most common flag reason. | ML lead; compliance principal | Re-run must score 0 on the full set and on at least 20 new held-out forward-looking cases [ASSUMPTION: count], not only the 2 fixed cases. | Yes |
| No decision on whether prompts are records (SEC 17a-4, FINRA 4511). Prompts that are not kept cannot be recovered. | Records management; counsel | Records meeting 2026-10-24. Until then, retain prompts firm-side from day one (confirm with counsel). | Yes |

Also blocking: tests for the remaining high-harm failure checks (recommendations, figures, other clients' data, wrong recipient, injected content), owned by the engineering lead and ML lead; alerts and a named on-call owner, owned by the engineering lead; unconditional compliance sign-off, owned by the compliance principal. **Correction:** the launch status reports "advisors approving without reading" as mitigated. The shipped step covers wording only, not dropped action items, which is what caused A1's client complaint. The action-list and seeded-error fixes are due 2026-11-17 [PROPOSED] (product lead).

## Decisions needed

**1. Pilot scope, success threshold and comparison branch** (needed by 2026-10-23 [PROPOSED], before the re-run)
- Option A: one branch, notes only, with the other branch as the comparison group. This matches the brief and eval plan. Trade-off: 13 or so pilot advisors instead of 26 [ASSUMPTION: split], and the account-id path is switched off.
- Option B: two branches with account data. Trade-off: the brief, the eval figures check and the Reg S-P review must be redone, and there is no comparison group left. 2026-11-03 very likely slips.
- Recommendation: **A.** It keeps the passed gates valid and lets us show whether Beacon moved the one-day rate. Set the minimum gain over each branch's own baseline now. It cannot be set once data arrives.

**2. If the vendor amendment is not signed by 2026-10-29** (needed by 2026-10-29)
- Option A: move the launch date. Trade-off: training on 2026-10-30 may need a 15-minute refresher.
- Option B: pilot with names removed from notes. Trade-off: client data is still exposed under 30-day retention, and a Reg S-P incident would likely end the pilot.
- Recommendation: **A.** A late start is recoverable. A Reg S-P incident is not.

**3. The 70% goal for this year** (needed by 2026-11-03)
- Option A: move the 70% goal to next year, or restate it for pilot branches. Trade-off: you report a miss on the annual goal now.
- Option B: keep it. Trade-off: pressure to expand before the pilot gates are read.
- Recommendation: **A.** A two-branch pilot starting in November cannot move the firm-wide rate this year.

## Next milestones

| Milestone | Date | Owner |
|---|---|---|
| Records decision on prompts | 2026-10-24 | Records management; counsel |
| Promissory-language eval re-run | 2026-10-27 | ML lead; compliance principal |
| Vendor zero-retention response | 2026-10-29 | Procurement lead; legal |
| Advisor training; go/no-go re-review | 2026-10-30 (review [PROPOSED]) | Product lead; VP of Wealth Technology with compliance principal |
| Pilot start, only if the re-review is GO | 2026-11-03 | VP of Wealth Technology |
| Counsel answers (records, 2210, Reg BI, Reg S-P, AI disclosure) | 2026-11-13 [PROPOSED] | Counsel |
| Fast-follows: action-list view, seeded-error test | 2026-11-17 [PROPOSED] | Product lead; compliance principal |
