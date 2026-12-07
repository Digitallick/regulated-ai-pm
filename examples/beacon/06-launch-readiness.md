# Launch readiness: Beacon (post-meeting client follow-up emails), pilot

**Date:** 2026-10-20 | **Review owner:** VP of Wealth Technology [ASSUMPTION: signer of the pilot gate in the eval plan] | **Artifacts used:** `examples/beacon/00-inputs/launch-status.md` (primary evidence), `product/beacon/03-brief.md`, `product/beacon/04-eval-plan.md`, `product/beacon/05-pre-mortem.md`. `01-discovery.md` and `02-pr-faq.md` were used only as the brief summarises them.

## Verdict

**NO-GO**

Seven launch-blocking items are not met. The ones that decide it:
- The eval gate failed on promissory or forward-looking language: 2 failures in 120, against a threshold of 0.
- Only 2 of the 6 S4 failure categories have tested production mechanisms in evidence.
- Nobody has decided whether prompts must be retained as records.
- Data and IP policy is not approved, and it blocks this launch because customer data would leave the firm. The vendor contract still allows 30-day prompt retention. Legal requires zero retention before client data is sent.
- Compliance sign-off is conditional.
- Alerting and a named on-call owner are not in place.
- All five launch-blocking risks in the pre-mortem are still open: vendor retention, the promissory-language gate, the scope conflict, the missing success threshold and comparison branch, and whether prompts are records. The biggest is the scope conflict. The brief is one branch with notes only. The launch status is two branches with an account-id check, which implies account data reaches the model.

The 2026-11-03 start does not change this. The earliest re-review is 2026-10-30 [PROPOSED]. That is after the eval re-run on 2026-10-27 and the vendor response on 2026-10-29.

## Launch scope

- **What:** Beacon drafts a follow-up email with a linked action list from the advisor's saved CRM meeting notes. The advisor edits and approves every draft. Sending is a separate advisor action. There are no agent actions.
- **To whom:** 26 advisors at two branches, Boston and Phoenix (launch status). This conflicts with the brief, which specifies one pilot branch plus a comparison branch. The conflict is unresolved (see Checklist).
- **When:** 2026-11-03 (launch status).
- **Stage:** Pilot, behind a feature flag. The brief's Stage 0 gate has no evidence that it was passed: the CRM timing analysis, concierge pilot and nudge test are not in the launch status. Neither does Stage 1 (zero-retention contract, counsel answers).

## Checklist

| Item | Blocking | Status | Evidence | Owner |
|---|---|---|---|---|
| Outcome metrics instrumented, with a baseline | Yes | Met | Follow-up within one day and median follow-up time are instrumented in the CRM. Baseline recorded: 38%, 2.0 days (launch status). Caveat: these match the firm-wide figures, while the brief asks for a pilot-branch baseline. The success threshold and comparison group are missing (see the pre-mortem row). | CRM analytics |
| Eval gates met, results attached | Yes | **Not met** | Golden set of 120 anonymised past meetings run 2026-10-14. All thresholds met except promissory or forward-looking language: 2 failures in 120 against 0. Re-run planned for 2026-10-27, and "planned" is not met. No result file is attached. Also missing: the eval plan's 150-case set, error-analysis counts, judge alignment and adversarial set results. The pre-mortem requires the re-run to pass on at least 20 new held-out forward-looking cases [ASSUMPTION: count], not only on the 2 fixed cases. | ML lead |
| S4 failures have production mechanisms | Yes | **Not met** | Tested: the account-id match check for wrong-account data, and the promissory-language check on the firm's term list. No evidence for the other S4 categories in the eval plan: the recommendation check, the block on figures not in the notes, the check for another client's personal data, the wrong-recipient code tests, and the URL/address output filter for injected content. Security's injection tests cover the input side only. | ML lead; engineering lead [ASSUMPTION] |
| Human review: role, trigger, time budget | Yes | Met, with gaps | The advisor approves every draft. Trigger: every draft. Time budget: same business day as the meeting (brief). The compliance principal samples 10% of pilot emails every week. Owners are named (launch status). Gaps: no backup reviewer, and no per-email time budget for compliance sampling (pre-mortem stories 6 and 9). The "review each highlighted sentence" step covers wording only, not dropped or misread action items. | Advisors; compliance principal |
| Agent oversight (if actions exist) | Yes if actions | N/A | No agent actions: Beacon drafts only, and sending is a separate advisor action (launch status). Remaining risk: assistants may approve under the advisor's session (pre-mortem story 13). That is covered by a condition below. | Compliance principal |
| Audit trail retained as required | Yes (regulated) | **Not met** | Drafts, edits and approvals are retained with the email record. Records management has not confirmed whether prompts must be retained under SEC 17a-4 and FINRA 4511; a meeting is booked for 2026-10-24. Prompts lost before a decision cannot be recovered. Confirm with counsel. | Records management; counsel |
| Security review incl. adversarial testing | Yes | Met | Signed off 2026-10-10, including prompt injection tests on meeting notes (launch status). | Security [owner not named in inputs] |
| Data and IP policy approved | Yes (customer data leaves the firm) | **Not met** | Customer data would leave the firm: meeting notes go to the vendor, and the launch status's account-id check implies account data can reach the model, so this row is blocking. The contract still allows 30-day prompt retention, and legal requires zero retention before client data is sent. Vendor response expected 2026-10-29. No evidence that no-training-on-firm-data is confirmed (brief). Regulation S-P exposure; confirm with counsel. | Procurement lead; legal |
| Regulatory and compliance sign-off (confirm with counsel) | Yes (regulated) | **Not met** | Sign-off is conditional on the retention issue and the promissory-language re-run (launch status). Counsel questions in the brief are open, due 2026-11-13 [PROPOSED]: 17a-4/4511 records, 2210 correspondence status, Reg BI, Reg S-P, AI disclosure. This review names possible obligations. It is not legal advice. | Compliance principal; counsel |
| Staged rollout with kill switch | Yes | Met | Two branches behind a feature flag with a kill switch (launch status). The audience is contained at 26 advisors. Whether it should be two branches or one is part of the scope decision below. | Engineering lead [ASSUMPTION] |
| Monitoring and on-call | Yes | **Not met** | The dashboard is live. The on-call rotation starts at pilot launch, so it is planned, not live. No alerting is evidenced for the eval plan's online signals: any S4 event, flag rate above 3.1%, override share, filter blocks. No on-call owner is named. | Engineering lead [ASSUMPTION] |
| Rollback tested end to end | Yes | Met | Rollback tested in staging on 2026-10-16 (launch status). Rollback returns advisors to today's workflow. | Engineering lead [ASSUMPTION] |
| Pre-mortem launch-blocking risks resolved | Yes | **Not met** | Closed: none of the five. The launch status reports "advisors approving without reading" as mitigated, but that risk was fast-follow in the pre-mortem, and the shipped step covers wording only. Open: (1) vendor zero retention; (2) promissory-language gate; (3) scope conflict, launch status vs brief: two branches vs one, account-id check vs no account data, 120 vs 150 cases; (4) no written success threshold or comparison branch; (5) prompt retention default. | VP of Wealth Technology; see the pre-mortem for each owner |
| Support and communications ready | No | **Not met** | Help article published. Advisor training is scheduled for 2026-10-30, so it is planned, not done. | Product lead [ASSUMPTION] |

## Conditions

These must close before the verdict can change. Every blocking row must be met at the re-review.

| Condition | Owner | Due |
|---|---|---|
| Write down one pilot scope: branches, comparison branch, and whether account data is in the prompt. If account data is in, update the brief, rerun the eval gate with the figures check, and redo the Reg S-P data-flow review. | VP of Wealth Technology | 2026-10-30 [PROPOSED] |
| Promissory-language re-run scores 0 on the full golden set and on at least 20 held-out forward-looking cases labelled by the compliance principal [ASSUMPTION: count]. Attach the results. | ML lead; compliance principal | 2026-10-27 |
| Test evidence for the production mechanism of each remaining S4 category: recommendation, figures, other client's data, wrong recipient, injected content (output filter). | Engineering lead; ML lead | 2026-10-30 [PROPOSED] |
| Signed vendor amendment for zero prompt retention and no training on firm data. No client notes pass through the gateway until it is on file. | Procurement lead; legal | 2026-10-29 |
| Written records decision on prompts. Until counsel decides, retain prompts firm-side by default from day one (confirm with counsel). | Records management; counsel | 2026-10-24 |
| Unconditional compliance sign-off for the pilot. | Compliance principal | 2026-10-30 [PROPOSED] |
| Alerts live for every signal in the eval plan's online monitoring, and a named on-call owner before first traffic. | Engineering lead | 2026-10-30 [PROPOSED] |
| Written success threshold over each branch's own baseline, and a named comparison branch. Pilot-branch baselines recorded. | VP of Wealth Technology; CRM analytics | 2026-10-30 [PROPOSED] |
| Non-blocking, due before first traffic: advisor training delivered. If the launch moves more than a week past training, rerun a 15-minute refresher. | Product lead | 2026-10-30, refresher as needed |
| Non-blocking, due before first traffic: backup reviewer named for compliance sampling, with the sampled count reported weekly against the 10% target. | VP of Wealth Technology | 2026-10-30 [PROPOSED] |
| Fast-follow: action list must be viewed before approval, the "unmatched note lines" indicator, and the seeded-error test running. Until then, compliance sampling checks each sampled email against its notes. | Product lead; compliance principal | 2026-11-17 [PROPOSED] |
| Fast-follow: pilot training says only the advisor approves. Compliance checks with Phoenix how assistants use advisor sessions. | Compliance principal; engineering lead | 2026-11-17 [PROPOSED] |

## Decision record

- **Decided by:** VP of Wealth Technology with the compliance principal [ASSUMPTION: pilot-gate signers named in the eval plan; the inputs do not record who made this decision].
- **Date:** 2026-10-20.
- **Verdict:** NO-GO. Seven launch-blocking items are not met: eval gates, S4 production mechanisms, audit trail, data and IP policy, compliance sign-off, monitoring and on-call, and pre-mortem risks. Data and IP policy is blocking because customer data would leave the firm under a contract that still allows 30-day prompt retention.
- **Next review:** 2026-10-30 [PROPOSED], at the go or no-go the pre-mortem set. That is after the 2026-10-24 records meeting, the 2026-10-27 re-run and the 2026-10-29 vendor response. If the vendor amendment is not signed by 2026-10-29, the 2026-11-03 date moves, and the review is rescheduled for when it is on file.
