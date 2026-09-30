# Pre-mortem: Beacon (post-meeting client follow-up emails)

**Date:** 2026-09-29, written against the launch status dated 2026-10-20 | **Facilitator:** Product lead [ASSUMPTION] | **Launch:** Pilot for 26 advisors in Boston and Phoenix, behind a feature flag, starting 2026-11-03 (per `launch-status.md`)
**Artifacts used:** `product/beacon/03-brief.md`, `product/beacon/04-eval-plan.md`, `examples/beacon/00-inputs/context.md`, `examples/beacon/00-inputs/interviews.md`, `examples/beacon/00-inputs/launch-status.md`. `01-discovery.md` and `02-pr-faq.md` were used only as the brief summarises them.

**It is six months after launch (about 2027-05-03) and this failed. Failure means any of:**
- The pilot advisors' share of meetings followed up within one business day did not rise meaningfully over their own 38% baseline, or nobody can tell whether it did.
- The compliance flag rate on Beacon-drafted emails went above 3.1%.
- A single S4 event reached a client: forward-looking or promissory wording, a recommendation, another client's data or figures, a wrong recipient, or injected content.
- A Regulation S-P incident, or a records gap under SEC 17a-4 or FINRA 4511.
- Compliance or legal stopped the pilot, and the firm dropped Beacon.

## Launch-blocking risks

These must be closed before 2026-11-03. If any is still open at the go or no-go on 2026-10-30 [PROPOSED date], the launch moves.

1. **The vendor contract still allows 30-day prompt retention.** Legal requires zero retention before any client data is sent. The vendor's response is due 2026-10-29, three business days before launch. Owner: procurement lead, with legal. Mitigation: the gateway sends no client notes until the signed amendment is on file. If it is not signed by 2026-10-29, the launch date moves. Do not run a "notes with names removed" workaround in a live pilot.
2. **Promissory or forward-looking language failed the eval gate: 2 failures in 120 against a threshold of 0.** This is the firm's most common flag reason today. Owner: ML lead, with the compliance principal. Mitigation: the re-run on 2026-10-27 must score 0 on the full set *and* on at least 20 new forward-looking cases the fix was not tuned on [ASSUMPTION: count], labelled by the compliance principal. Passing only the two fixed cases is not a pass.
3. **Pilot scope in the launch status does not match the brief.** The launch status describes two branches, 26 advisors, a 120-case golden set and an account-id match check. The brief and eval plan describe one branch, notes-only, no account data of any kind, and a 150-case golden set. A wrong-account check suggests account data is reaching the model, which the brief excludes. Owner: VP of Wealth Technology. Mitigation: write down one scope before 2026-10-30. Say whether account data is in the prompt. If it is, the brief, eval plan (the figures check assumes none) and the Reg S-P review must be redone for that scope.
4. **No success threshold and no comparison group.** The brief requires both, set before the pilot starts. The launch status names neither. With both instrumented branches in the pilot, there is no comparison branch left. Owner: VP of Wealth Technology, with CRM analytics. Mitigation: before launch, write down the minimum gain over each branch's own baseline that counts as success, and name a comparison branch. This cannot be done after the data arrives.
5. **Nobody has decided whether prompts are records, and prompts are lost if we guess wrong.** Records management meets on 2026-10-24. A 17a-4 or 4511 gap cannot be fixed later, because the prompts will be gone. Owner: records management, with counsel. Mitigation: from day one of the pilot, keep prompts on the firm side with the email record by default until counsel says otherwise. This is separate from the vendor-side zero retention in item 1. Confirm with counsel; this is not legal advice.

## Failure stories

| # | Category | Story (what happened and why) |
|---|---|---|
| 1 | AI harm to the end customer | A client received a follow-up saying the market "should turn around next year". The notes held the advisor's own remark, the draft repeated it, and the term list missed the paraphrase. The fix after the 2-in-120 result had covered only the phrases that failed. |
| 2 | AI harm to the end customer | A client never received the transfer form they were promised, the same failure A1 described. Beacon dropped the item from thin dictated notes. The advisor approved the draft because the action list looked complete. |
| 3 | Trust: too much reliance | Advisors learned to click "review each highlighted sentence" in seconds. Drafts looked polished, as C1 had feared. The highlight step only covered flagged wording, so dropped and misread action items passed straight through. Nobody measured this because the seeded-error test was never built. |
| 4 | Trust: too little reliance | Phoenix advisors stopped opening drafts within three weeks. The phrase check highlighted about one harmless sentence per email, and A2-style advisors found the drafts no better than their own templates. The one-day rate did not move. |
| 5 | Regulatory or supervisory finding | An exam asked for the prompts behind sampled Beacon emails. They had not been kept because the 2026-10-24 records meeting ended without a decision and the default was not to retain. The finding was about recordkeeping, not the content. |
| 6 | Regulatory or supervisory finding | A reviewer asked who supervised Beacon output. The firm pointed to advisor approval, but the brief itself says an advisor approving their own draft is not supervisory review. The weekly 10% sampling had fallen behind (story 9). |
| 7 | Data or security incident | Client notes went to the vendor under the 30-day retention clause because the pilot started while the amendment was "nearly signed". It became a Regulation S-P matter, and legal stopped the pilot. |
| 8 | Data or security incident | A client with several accounts got a draft with figures from another account. The account-id match check caught the account mix-ups it was tested for, but not a figure copied from notes that covered two accounts. This could only happen because account data was in scope, which the brief had excluded. |
| 9 | Operational load | The compliance principal was also labelling every S4 golden-set case, reviewing every judge hit and approving phrase rules, on top of 10% pilot sampling. Sampling slipped to "when there is time". Flag-rate numbers for Beacon emails became too thin to read. |
| 10 | Adoption stalls | Beacon made drafts faster, but advisors still batched follow-ups on Fridays. Drafting time was never the main cause. The CRM timing analysis and concierge pilot in the brief's Stage 0 were skipped, so the team found this out after the build. |
| 11 | Adoption stalls (measurement) | At the end of the pilot the one-day rate had risen in both branches. With no comparison branch and no threshold set in advance, leadership could not agree whether Beacon worked. Expansion stalled in argument. |
| 12 | Dependency failure | The vendor response arrived late, and the launch slipped past the scheduled training on 2026-10-30. When the pilot started three weeks later, advisors had forgotten the training, and early drafts were misused. |
| 13 | The AI takes or enables an action it should not | An assistant (A4's workflow) opened drafts under the advisor's session and approved them. Review evidence showed "advisor approved" for emails the advisor never saw. Assistant approval was undecided and out of scope, but nothing stopped it in Phoenix. |
| 14 | Cost blowout | Not a pilot risk. See Paper tigers. |

## Tigers

| Risk | Triage | Owner | Mitigation | Signal |
|---|---|---|---|---|
| Vendor retention not at zero when the pilot starts (story 7) | Launch-blocking | Procurement lead; legal | No client data through the gateway until the signed amendment is on file. The launch moves if it is not signed by 2026-10-29. | Amendment not countersigned by 2026-10-29 |
| Forward-looking or promissory wording reaches a client (story 1) | Launch-blocking | ML lead; compliance principal | Re-run on 2026-10-27 scores 0, including new held-out paraphrase cases. The pre-send phrase check runs on final text including advisor edits. Every Beacon email that the compliance principal samples is checked for this category. | Any forward-looking flag on a Beacon email in sampling; any production phrase-check hit that is overridden and sent |
| Prompts not retained as records (story 5) | Launch-blocking | Records management; counsel | Retain prompts, drafts and edits firm-side by default from day one until counsel decides (confirm with counsel) | 2026-10-24 meeting ends with no written decision |
| No success threshold or comparison group (story 11) | Launch-blocking | VP of Wealth Technology; CRM analytics | Written threshold and a named comparison branch before 2026-11-03 | Launch day arrives without both on paper |
| Rubber-stamping hides dropped and misread items (stories 2, 3) | Fast-follow, due 2026-11-17 [PROPOSED] | Product lead; compliance principal | The shipped highlight step only covers wording. Add the brief's "action list must be viewed before approval" and the "unmatched note lines" indicator. Start the seeded-error test by week 2. Until then, compliance sampling compares each sampled email against its notes, not only its wording. | Approvals under 30 s with no edits and action list not viewed, rising for 2 weeks [ASSUMPTION, from eval plan]; seeded-error catch rate below 90% [ASSUMPTION] |
| Phrase-check false alarms teach advisors to click through (story 4) | Track | Compliance principal | Measure false alarms against last quarter's sample before launch. Tune the term list weekly during the pilot. Keep recall ahead of false alarms (brief), but watch the override share. | Override share above 20% [ASSUMPTION]; drafts opened per meeting falling week on week |
| Compliance principal overloaded (story 9) | Track | VP of Wealth Technology | Name a backup reviewer for pilot sampling. Split golden-set labelling across a second compliance reviewer. Report weekly how many emails were sampled against the 10% target. | Weekly sample count below the 10% target for 2 consecutive weeks |
| Drafting time is not what delays follow-up (story 10) | Track | Product lead; CRM analytics | Run the CRM timing analysis on pilot data from week 1. Compare when drafts are ready with when emails are sent. If sends still cluster on Fridays, stop and test the nudge (brief stop condition). | Median time from draft-ready to send over 1 business day; send-day distribution still peaks on Friday |
| Assistant approves under the advisor's session (story 13) | Fast-follow, due 2026-11-17 [PROPOSED] | Compliance principal; engineering lead | Until the approval model is decided, pilot training says that only the advisor approves. Compliance checks with Phoenix branch management how assistants use advisor sessions today. | Approvals recorded while the advisor is marked out of office or in another meeting; branch reports of assistants using Beacon |
| Late vendor answer pushes launch past training (story 12) | Track | Product lead | If the launch moves, rerun a 15-minute refresher in the week of the new launch date | Launch date moves more than 1 week after 2026-10-30 training |

## Paper tigers

| Risk | Why it is not a real threat |
|---|---|
| Model or gateway outage | Beacon only drafts. The fallback is "Draft not available. Write your follow-up as usual", which is today's workflow. Harm is low and already rated low in the brief. |
| Cost blowout | 26 advisors, one draft per meeting. A1's 14 meetings a week is the only volume point, and she is a high-volume advisor. The brief already lists how to cut cost if needed: generate on open, cap regenerations. Cost is unknown, though, so the engineering lead still owes the per-draft figure before Stage 3. At pilot scale this does not threaten the outcome. |
| Beacon sends email on its own | There are no agent actions. Sending is a separate advisor step, and the model cannot set the recipient. The risk that remains is a human one (rubber-stamping, assistants), and it is covered under Tigers. |
| Wrong recipient | The recipient comes from the CRM client record, not model output. Send is blocked if the contact changed since drafting. This is a code property with tests, not a model behaviour. |
| Prompt injection through meeting notes | Security signed off on 2026-10-10, including injection tests on notes. Notes are typed or dictated by advisors. The output filter blocks URLs and addresses not in the notes. Keep the quarterly adversarial tests, but this is not a launch threat. |
| Output becomes retail communication under FINRA 2210 | One draft per meeting and per client, with no bulk or reusable drafts. That keeps output as correspondence, which is C1's concern. Counsel still needs to confirm, but the design already avoids the trigger. |
| Rollback fails | Feature flag and kill switch exist, and rollback was tested in staging on 2026-10-16. Failure means returning to today's workflow. |

## Elephants

| Issue | Triage | Owner | What we will do |
|---|---|---|---|
| **The launch status and the brief describe different products.** The launch status has two branches, account-id checks (so account data), and a 120-case golden set. The brief and eval plan have one branch, notes-only and 150 cases. The eval plan flagged this and nobody has answered. Every gate so far may have been passed against the wrong scope. | Launch-blocking | VP of Wealth Technology | Decide on one scope in writing by 2026-10-30. If account data is in, rerun the eval gate with the figures check, redo the Reg S-P data flow, and update the brief. |
| **The brief's own build gate was skipped.** The brief says the build waits for evidence that drafting time causes the delay (CRM timing analysis, concierge pilot, nudge test). The launch status mentions none of these. A2 already sends most follow-ups within a day using templates, and the brief notes batching habit may be the real cause. | Track (converted to an early pilot read-out) | Product lead | Run the CRM timing analysis on baseline data now, and on pilot data at week 2. Keep the brief's stop condition live: if advisors with a ready draft still send on Friday, stop and test the nudge. |
| **The firm goal cannot be met this year from this pilot.** The goal is 70% within one business day "for the year". A two-branch pilot starting in November cannot move the firm-wide rate much. That creates pressure to expand before the pilot gates are read. | Track | VP of Wealth Technology | Say plainly that the 70% goal moves to next year, or restate it for the pilot branches. Expansion only goes ahead through the Stage 3 gate in the brief. |
| **"Launch-blocking risk mitigated" is claimed for rubber-stamping, but the fix covers wording only.** The "review each highlighted sentence" step, shipped 2026-10-17, does nothing for dropped or misread action items, which caused A1's real complaint. The seeded-error test that would measure it is not in the launch status. | Fast-follow, due 2026-11-17 [PROPOSED] | Product lead; compliance principal | Stop reporting this risk as closed. Ship the action-list view and the seeded-error test by week 2, as in Tigers. |
| **One compliance principal carries the whole supervisory load.** Pilot sampling at 10%, S4 labelling, judge hits, term list and phrase-rule approval all go to C1. With 26 advisors this could be dozens of emails a week [ASSUMPTION: no pilot volume data], plus normal duties. Nobody has named a backup. | Track | VP of Wealth Technology | Name a backup reviewer before launch and publish the weekly sampled count. |
| **Clients were never asked.** Six interviews: four advisors, one compliance principal, one operations lead. No clients. Whether clients value a next-day email, or notice AI-drafted text, is unknown. So is whether the retention link in the survey holds (no effect size is given). | Track | Product lead | Run the 5 to 8 client interviews in the brief during the pilot, before Stage 3. |

## Signals to watch

| Signal | Threshold | Owner |
|---|---|---|
| Any S4 event reaching a client (forward-looking wording, recommendation, other client's data or figures, wrong recipient, injected content, Reg S-P incident) | Any single event: kill switch, incident process | Engineering lead (kill switch); compliance principal |
| Compliance flag rate, Beacon emails vs non-Beacon emails | Above 3.1%, or above the non-Beacon rate for 2 consecutive weeks [ASSUMPTION] | Compliance principal |
| Weekly compliance sample count vs the 10% target | Below target for 2 consecutive weeks | VP of Wealth Technology |
| Fast approvals: under 30 s open, action list not viewed, no edits [ASSUMPTION] | Share rising for 2 consecutive weeks | Product lead; compliance principal |
| Seeded-error catch rate (from week 2) | Below 90% [ASSUMPTION] | Product lead |
| Phrase highlights acknowledged without edit | Above 20% [ASSUMPTION] or rising | Compliance principal |
| Action items added by advisors (proxy for dropped items) | Above 10% of drafts [ASSUMPTION] | Product lead |
| Share of pilot meetings where the draft is opened | Falls for 3 consecutive weeks [ASSUMPTION] | Product lead |
| Median time from draft-ready to email sent; share of sends on Friday | Median above 1 business day, or Friday still the peak send day at week 4 [ASSUMPTION] | Product lead; CRM analytics |
| One-day follow-up rate, pilot branches vs own baseline and comparison branch | Below the threshold set before launch, at the pilot read-out | VP of Wealth Technology; CRM analytics |
| Approvals recorded while the advisor is out of office or in another meeting | Any occurrence | Compliance principal |
