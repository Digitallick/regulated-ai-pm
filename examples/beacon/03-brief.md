# Brief: Beacon (post-meeting client follow-up emails)

**Date:** 2026-09-29 | **Owner:** VP of Wealth Technology | **Status:** Draft | **Target release:** Notes-only drafting pilot at one branch, after the no-software tests pass [date: OPEN, VP of Wealth Technology]
**Artifacts used:** `product/beacon/01-discovery.md`, `product/beacon/02-pr-faq.md`, `examples/beacon/00-inputs/context.md`

## Summary

Only 38% of Harborline client meetings get a follow-up within one business day. The median is 2.0 business days. Advisors batch follow-ups because turning rough notes into a readable, compliant email is slow, and promised items sometimes get dropped. Beacon drafts the follow-up from the advisor's saved CRM meeting notes. The draft lists each promised action item, links it to its source line in the notes, and avoids statements about future returns. The advisor edits and approves every draft, and nothing is sent automatically. The main risk is that polished drafts get approved unread and the 3.1% compliance flag rate rises. That risk is contained by a pre-send risky-phrase check, review evidence for compliance, a seeded-error test in the pilot, and no account figures in version 1. Success means pilot advisors' one-day follow-up rate rises over their own baseline and over a comparison branch while the flag rate stays at or below 3.1%. The build waits on two things: evidence that drafting time really causes the delay, and a zero-retention vendor contract.

## Outcome gate

Carried over from the PR-FAQ without change. The only addition is the stop condition, which the PR-FAQ listed under its internal FAQ.

| Question | Answer |
|---|---|
| Customer and problem | **Advisors** (about 400 across 30 branches) write a follow-up after every client meeting. They have to turn fragmentary notes into something "a client can read" (A1). Some rewrite for 20 to 30 minutes to be sure the wording is allowed (A3). They also have to remember every promised item (A1). Follow-ups batch to Friday or slip by days. Some get flagged for forward-looking language ("should recover by spring", A2). Some drop a promised item: a beneficiary form never arrived, and the client complained. **Clients** receive the email, but none were interviewed. |
| Business goal and measure | Raise the share of client meetings followed up within one business day from 38% to 70% this year. Measured in CRM as the time from meeting to follow-up sent. The firm's client survey links timely follow-up to retention; no effect size is given. **Guardrail:** the flag rate in weekly compliance sampling stays at or below 3.1%. Owner: VP of Wealth Technology. |
| Why AI, and the simpler option rejected | Templates exist today (A2), but they "sound like a robot" and cannot turn each meeting's notes into an email or pull out promised items. A compliance-approved phrase library handles wording but not drafting time. A next-morning CRM nudge handles forgetting but not the work. A draft generated from each meeting's own notes is the only option that covers drafting time, action items and personal tone together. **Caveat:** none of the simpler options has been tested. The nudge and the phrase library run alongside the concierge pilot, and if either closes the gap on its own, it wins. |
| Stop condition | Stop the drafting build and test the nudge instead if the CRM timing analysis or the concierge pilot shows drafting time is not what delays follow-up (for example, advisors given a draft still send on Friday). Also stop if the pilot flag rate rises above 3.1%, or if pilot advisors show no meaningful gain over their baseline [threshold: ASSUMPTION, set before the pilot starts]. |

## Users and jobs

| User | Job story | Evidence (from discovery) |
|---|---|---|
| Advisor (primary) | When I finish a client meeting with only rough notes, I want to turn them into a readable email quickly, so I can follow up while the meeting is fresh instead of days later. | Moderate (A1, A2, A3, A4, advisors only; CRM baseline agrees) |
| Advisor (primary) | When I write to a client after a meeting, I want to know my wording stays within what I am allowed to say, so I can send it without rewriting it or getting flagged. | Strong (A2, A3, C1; flag data agrees) |
| Advisor (primary) | When I promise a client something in a meeting, I want the follow-up to capture exactly what was promised and what the client must provide, so nothing is dropped and the request can be processed first time. | Weak (A1, O1); high severity |
| Advisor (primary) | When I send a follow-up, I want it to sound like me, so the client reads it as personal attention rather than a form letter. | Weak (A2, partly A1) |
| Compliance principal (secondary) | When I sample advisor correspondence, I want to know each email was read and owned by the advisor and that its history is retained, so I can supervise it and meet recordkeeping obligations. | Weak (C1); treated as a launch constraint, not demand |
| Advisor assistant (secondary, not interviewed) | Drafts follow-ups from the advisor's dictated notes (A4). Who edits and who approves in this model is open. | Coverage gap |

**Also affected:**
- **Clients** receive the email. Not interviewed.
- **Operations** processes the service requests that follow-ups trigger. O1 estimates about a quarter arrive missing details.
- **Branch managers** are accountable for the metric. Not interviewed.

## 11-star exercise

Core moment: the advisor has just saved meeting notes and needs to get a follow-up to the client.

| Stars | Experience of the core moment |
|---|---|
| 1 | The advisor writes from scratch on Friday. A promised form is missing. Compliance flags a line about recovery. |
| 3 | A generic template gets pasted into Outlook and filled in by hand. It is fast, but it reads like a robot, and the advisor still has to remember the action items. |
| 5 | A draft built from the notes is waiting in the meeting record once the notes are saved. It lists the action items, each linked to its source line in the notes. Risky phrases in the advisor's edits are highlighted before sending. The advisor edits a few lines, approves, and sends the same day. |
| 7 | The 5-star experience, plus: the draft sounds like the advisor, and it states what the client must provide for each item. Where the notes are too thin, the draft says what is missing instead of guessing. Approved action items become complete service requests for operations. The advisor's assistant can prepare the draft for the advisor to approve. |
| 11 | The client has a clear, personal, correct summary in their inbox before they reach the car park. The forms they need are attached and pre-filled, with the right account's figures. Every promise is tracked until it is done. Compliance never needs to flag anything. |

**Target for this release:** 5 stars, plus the 7-star "say what is missing instead of guessing" behaviour. The 5-star moment tests the central bet: whether a ready draft changes when advisors send. Abstaining on thin notes addresses the highest-severity failure, a dropped or invented action item.

**Out of reach for now:**
- **Account figures and pre-filled forms.** These need account data, which version 1 leaves out. A2 and A4 distrust it, and wrong-account numbers are a known error (N4).
- **Instant sending.** Any path that skips advisor review conflicts with supervision (N6).
- **Automatic service requests.** Operations' link to follow-ups is unverified.
- **Assistant workflow.** Waits on compliance's decision on who approves.
- **Learned personal voice.** Needs a decision on retaining and using advisor edits (records, data policy).

## Experience design

| Phase | Decision |
|---|---|
| Initially | A short first-run panel in the meeting record says what Beacon does: it drafts from this meeting's notes only, lists action items, never writes about performance or future returns, and never sends by itself. It also says what it does not do: no account figures, no replacement for compliance review. Limits are stated in plain words, for example "It can miss or misread items in short or dictated notes. Check the action list against your notes." Once the pilot is measured, the observed miss rate from the eval plan replaces the generic warning. |
| During interaction | Drafting starts when notes are saved, so the draft is waiting when the advisor opens the record. There are no pop-ups or emails about drafts [PROPOSED]. The draft sits next to the notes, with the action-item list in its own panel. Each item links to its source line. The tone is professional and plain, one client, one email. Bias check: the draft uses only this meeting's notes and the client's name and contact details. Output is sampled across branches and client types for differences in tone and completeness (see eval plan). |
| When wrong | **Dismiss:** one action, "Write my own", closes the draft. Today's workflow is unchanged. **Correct:** the advisor edits inline; action items can be removed, edited or added without regenerating. Regenerate is available, and edits are kept or warned about before being replaced [PROPOSED]. **Scope when in doubt:** if the notes are too short or unclear to support a draft, Beacon says so and lists what it could not find, instead of filling gaps [PROPOSED threshold: eval plan]. **Explain:** every action item shows its source line. Highlighted risky phrases show the reason ("forward-looking statement about returns"). |
| Over time | **Memory:** no memory across meetings or clients in version 1. Each draft uses only the current meeting's notes. **Learning:** advisor edits and feedback flags are reviewed by the product lead and compliance principal. They feed prompt or rule changes, not automatic model training. **Change:** prompt, model or phrase-rule changes pass the eval plan's regression set before release, and advisors see a short "what changed" note in the panel. **Feedback:** a flag control on the whole draft and on each action item, with reasons (missing item, wrong detail, tone, risky wording). **Consequences:** the approve button says "Send to [client name] from your firm email. This will be retained and may be sampled by compliance." **Global controls:** per-advisor opt-out [OPEN: product lead], branch-level switch for administrators, firm-wide kill switch (engineering lead). |

**Trust and explanation:**
- **Sources are shown instead of confidence scores.** Each action item links to the note line it came from. Body text is marked as AI-drafted until the advisor edits it.
- **Checking what is missing, not only what is present.** A single "unmatched note lines" indicator shows note lines that produced nothing in the draft [PROPOSED]. This targets the dropped-form failure A1 described.
- **Over-trust is the bigger risk.** C1 fears unread approvals. The design uses friction only where it pays off: the action list must be viewed before approving [PROPOSED]. The pilot measures review with the seeded-error test.
- **Which error is worse.** A missing action item (false negative) is worse than an extra one, because an extra one is visible and easy to delete. The risky-phrase check should favour recall and accept some false alarms. The balance is set in the eval plan with C1.

**Control and automation:**
- **The advisor always decides** whether to use the draft, what it says, and whether and when it is sent. There is no auto-send.
- **Automatic:** draft generation when notes are saved, and the risky-phrase check on the final text before send.
- **Compliance keeps** its existing weekly sampling.

## Scope and non-goals

**In scope:**
- A draft follow-up email for one client, from the notes of one meeting saved in the CRM, in the pilot branch.
- A list of action items with what the client must provide, each linked to its source note line.
- A risky-phrase check on the text as the advisor is about to send it.
- Advisor edit and approve, then send through the firm's email system.
- Records and review evidence as decided by counsel and compliance.
- Feedback controls, opt-out, and a kill switch.

**Not in this release:**
- **Account data of any kind:** holdings, balances, transactions, performance. The original idea in `context.md` included account data. The PR-FAQ removed it, and this brief follows the PR-FAQ.
- **Open service requests from the account system.**
- **Auto-send, scheduled send, or bulk drafts across clients.** Bulk drafts also avoid the FINRA 2210 retail-communication threshold.
- **Recommendations or restating recommendations.**
- **Attachments or pre-filled forms.**
- **Assistant drafting on an advisor's behalf** until compliance decides who approves.
- **Learning a personal voice from past emails.**
- **Client-facing disclosure changes** beyond what counsel requires.

## Model data and provenance

| Input | Source | Retention | Access | Shown to user? |
|---|---|---|---|---|
| Meeting notes (this meeting only) | Advisor CRM meeting record | In CRM per firm policy. At the vendor: zero retention required before launch (contract currently allows 30 days). | Advisor who owns the meeting. Compliance via sampling. [OPEN: assistant access] | Yes, side by side with the draft |
| Client name and email contact | CRM client record | As CRM | As CRM | Yes, in the draft header |
| Advisor name and signature | CRM user profile | As CRM | Advisor | Yes |
| System prompt and phrase rules | Product team, with rules approved by the compliance principal | Versioned in the repo; every draft stores its version ID | Product, engineering, compliance | No. Rule reasons are shown when a phrase is highlighted. |
| Prompt sent to the model | Assembled by the internal gateway | Firm side: [OPEN: counsel, 17a-4 / 4511]. Vendor side: zero. | Engineering on-call and compliance, by role, with an audit trail [PROPOSED] | No |
| Generated draft, advisor edits, sent email | Model output, then advisor | Sent email retained as correspondence under 17a-4 / 4511. Draft and edit history: [OPEN: counsel]. | Advisor; compliance; engineering by role | Yes |
| Review evidence (time open, action list viewed, edits made, phrase warnings shown and overridden) | Beacon event log | [OPEN: compliance principal plus counsel] | Compliance, product lead | To compliance; to the advisor on request [PROPOSED] |

**Provenance:**
- Each action item links to the note line it came from.
- Body text generated by Beacon is visually marked until edited.
- The stored record keeps the notes, the draft, the advisor's edits and the final sent text, so compliance can see what the advisor changed [PROPOSED, depends on the records decision].
- Whether the sent email itself discloses AI assistance is open (compliance principal plus counsel).

## Failure modes and fallbacks

| Failure | What the user sees | Harm | Detection | Fallback | Owner |
|---|---|---|---|---|---|
| Wrong content (misread note, invented action item, wrong client's details) | Draft states something the notes do not support, or an action item with no matching note line | High. The client acts on false information and operations gets a bad request. | Every action item must link to a note line; unlinked items are blocked from display [PROPOSED]. Advisor review. Eval plan grading of pilot drafts. Seeded-error test. | Advisor edits or deletes. Items with no source are not shown. Repeated reports on a prompt version trigger rollback to the prior version. | Product lead |
| Missing content (promised item dropped) | Draft omits an item that is in the notes | High (the A1 beneficiary-form complaint) | "Unmatched note lines" indicator [PROPOSED]. Audit of pilot emails against notes. | Advisor adds the item. The indicator points to the unused note lines. If notes are too thin, Beacon abstains and lists the gaps. | Product lead |
| Stale data | Draft uses an older version of notes edited after generation, or a changed client email address | Medium | Draft stores the notes version and the contact record version. Beacon compares them on open and on send. | "Your notes changed since this draft. Regenerate or keep?" Send is blocked if the client email address changed until the advisor confirms it [PROPOSED]. | Engineering lead |
| Personal data exposure (data reaching the vendor, the wrong recipient, or logs) | Usually invisible to the user. The worst case is a client receiving another client's details. | High (Regulation S-P) | Gateway enforces the vendor zero-retention contract. Only this meeting's notes are sent. Recipient comes from the meeting's client record, not model output. Log access is audited. | No client data is sent until zero retention is signed. The recipient field cannot be changed by the model. On an incident, use the kill switch and run the firm's Reg S-P incident process. | Engineering lead; legal for the contract |
| Prohibited or risky wording (forward-looking returns, promissory claims, recommendations) | Highlighted phrase with the reason before send | High (flags, 2210(d) content standards) | Instructions tell the model not to generate such language. The pre-send phrase check runs on the final text, including advisor edits. Compliance weekly sampling. | Advisor must edit or explicitly acknowledge each highlight before sending. Acknowledged overrides are logged for compliance [PROPOSED; C1 decides whether override is allowed]. | Compliance principal (rules); product lead (check) |
| Over-reliance (advisor approves without reading) | Nothing visible; errors reach clients | High (C1's main concern; hides every other failure) | Review evidence: time open, action list viewed, edit rate. Seeded-error catch rate in the pilot. Flag rate among Beacon emails compared with non-Beacon emails. | Action list must be viewed before approval [PROPOSED]. If the seeded-error catch rate falls below the eval-plan threshold, stop expansion and add friction or narrow scope. | Product lead; compliance principal |
| Model or tool unavailable | "Draft not available. Write your follow-up as usual." | Low | Gateway health checks and a timeout alert | Today's manual workflow, unchanged. Retry in the background; the draft appears if it finishes before the advisor starts writing [PROPOSED]. | Engineering lead |
| Malicious instructions in inputs | Draft behaves oddly, for example adding links or content not in the notes | Medium. Notes are typed by advisors, but may include pasted client email text or dictated content. | Notes are treated as data, not instructions, in the prompt. Output filter blocks URLs and addresses not present in the notes [PROPOSED]. Adversarial tests before launch. | Blocked output falls back to "Draft not available" and the event is logged for security review. | Engineering lead; security |

## Guardrails

| Area | Mechanism | Owner | Status |
|---|---|---|---|
| Security | Role-based access to prompts, drafts and logs, with an audit trail. Notes treated as untrusted data. URL and new-contact output filter. Prompt-injection and data-extraction tests before the pilot and quarterly after [PROPOSED cadence]. Alerting on filter blocks and unusual volume. Kill switch. | Engineering lead | Not started |
| Intellectual property | The sent email is the advisor's correspondence and the firm owns it, as with any other email (PR-FAQ). Confirm the vendor contract prohibits training on firm data. No third-party licensed content in the inputs. | Legal | Vendor training terms: OPEN |
| Data policy | Minimisation: only this meeting's notes plus the client's name, email and advisor signature; no account data. Vendor prompt retention of zero is required before any client data is sent (currently 30 days). Firm-side retention of prompts, drafts and edits is set by the records decision. The first-run panel tells advisors what data is used. | Legal (contract); engineering lead (enforcement) | **Blocker:** contract amendment pending |
| Regulatory compliance (confirm with counsel, not legal advice) | **FINRA 2210:** one draft per client meeting; no bulk or reusable drafts, so output stays correspondence; the phrase check supports the 2210(d) content standards. **FINRA 3110(b)(4):** existing weekly sampling continues. The advisor approving their own draft is not supervisory review. Review evidence goes to compliance. **SEC 17a-4 and FINRA 4511:** sent email retained as today; whether prompts, drafts and edits are records is an open question for counsel. **Regulation S-P:** zero-retention vendor contract, minimisation, incident process. **Regulation Best Interest:** drafts must not make or restate recommendations; enforced by instructions and the phrase check. **FINRA Regulatory Notice 24-09:** existing rules apply to generative AI. An owner is needed for tracking regulatory change. | Compliance principal; counsel | Counsel review: OPEN |
| Trust | Source links for every action item. AI-drafted text marked. Mandatory advisor approval, with no auto-send. Review evidence and seeded-error testing against rubber-stamping. The advisor's final text stays the advisor's. Output is sampled across branches and client types for tone and completeness (see eval plan). **Human review:** the advisor reviews every draft before sending (trigger: every draft; time budget: same business day as the meeting, to meet the goal). The compliance principal samples weekly, as today. | Product lead; compliance principal | Design stage |

## Cost and latency

The inputs give no vendor pricing, note length or firm-wide meeting volume, so every figure below is an [ASSUMPTION] placeholder until the engineering lead fills it in.

| Measure | Expected volume | 10x volume |
|---|---|---|
| Cost per call | [ASSUMPTION] = (prompt tokens + output tokens) × vendor price per token. Prompt = instructions + one meeting's notes; output = one email plus the action list. Inputs needed: vendor price and median note length from CRM. | Same per call, unless volume pricing applies |
| Cost per active user per month | [ASSUMPTION] = cost per call × drafts per advisor per month × (1 + regeneration rate). A1's ~14 meetings a week is the only volume data point, about 60 drafts a month for a high-volume advisor [ASSUMPTION: A1 is not typical]. | Pilot: one branch. 10x: roughly a third of the firm. Firm-wide: about 400 advisors [ASSUMPTION about the rollout path]. Needs CRM meeting counts. |
| Latency p50 / p95 | [PROPOSED] Draft ready within 30 s p50 / 2 min p95 of notes being saved. It runs in the background, so the real target is "ready before the advisor opens the record". Phrase check on send: under 1 s p95 [PROPOSED]. | Same targets. Gateway rate limits must be checked [OPEN: engineering lead]. |

**If over budget, degrade by:**
1. Generate on first open instead of on every notes save (removes drafts nobody opens).
2. Cap regenerations per meeting.
3. Move to a cheaper approved model tier only if it passes the eval plan's regression set.

The pre-send phrase check and advisor approval are never removed to save cost.

## Success metrics

| Type | Metric | Baseline | Launch threshold | Target |
|---|---|---|---|---|
| Customer outcome | Share of pilot advisors' meetings followed up within one business day, compared with their own baseline and a comparison branch | 38% firm-wide; pilot-branch baseline [OPEN] | Meaningful gain over own baseline and comparison branch [ASSUMPTION: threshold set before the pilot] | 70% (firm goal) |
| Customer outcome | Median meeting-to-follow-up time | 2.0 business days | Below pilot-branch baseline [ASSUMPTION] | Under 1 business day [ASSUMPTION, implied by the 70% goal] |
| Customer outcome | Promised items present in the sent email (audit against notes) | [OPEN: from the 20-note extraction test] | Set after the extraction test | [OPEN] |
| Business | Share of service requests missing details | About 25% (O1's estimate, unverified) | Measured baseline from operations data | Reduction [OPEN: operations lead] |
| Business | Client retention link | Survey link exists; no effect size | Not a pilot gate | [OPEN: VP of Wealth Technology] |
| Model quality | See eval plan (`04-eval-plan.md`, not yet written): failure taxonomy, action-item recall and precision, risky-phrase check recall and false-alarm rate against last quarter's sampled emails, abstention quality, tone | See eval plan | See eval plan | See eval plan |
| Guardrail (must not worsen) | Compliance flag rate in sampling, Beacon-drafted emails | 3.1% | At or below 3.1% | Below 3.1% |
| Guardrail (must not worsen) | Seeded-error catch rate in pilot review | None yet | Threshold in eval plan | See eval plan |
| Guardrail (must not worsen) | Reg S-P incidents or wrong-recipient emails | [OPEN: current rate] | Zero | Zero |
| Adoption (diagnostic) | Share of pilot meetings where the draft is opened, and share sent with edits | None | Tracked, not gated | Tracked |

## Rollout

**Hypothesis:** If advisors at one pilot branch get a notes-based draft with an action list as soon as they save meeting notes, then their share of meetings followed up within one business day rises meaningfully over their own baseline and a comparison branch within [ASSUMPTION: 6 to 8 weeks]. The compliance flag rate stays at or below 3.1%, and no promised-item omissions reach clients.

**First audience:** advisors at one pilot branch [OPEN: which branch, VP of Wealth Technology], with a comparable branch as a comparison group. Stage 0 uses 5 advisors in the concierge pilot.

**Stop criteria:**
- The CRM timing analysis or concierge pilot shows drafting time is not the bottleneck. Stop the build and test the nudge.
- The flag rate among Beacon-drafted emails rises above 3.1%.
- The seeded-error catch rate falls below the eval-plan threshold.
- Any Reg S-P incident or wrong-recipient email caused by Beacon. Pause immediately and use the kill switch.
- No meaningful gain over baseline at the end of the pilot [threshold: ASSUMPTION, set beforehand].

**Stages:**
0. **No-software tests.**
   - CRM timing analysis.
   - Two-week concierge pilot with 5 advisors.
   - Action-item extraction from 20 notes.
   - Phrase check against last quarter's sampled emails.
   - The nudge tested at one branch in parallel.

   *Gate:* drafting time is shown to drive delay, the phrase check has usable recall per C1, and the nudge alone does not close the gap.
1. **Preconditions.**
   - Vendor zero-retention amendment signed.
   - Counsel answers on records, 2210 and Reg S-P.
   - Compliance agrees on the review evidence.
   - Eval plan written with thresholds.
   - Adversarial tests passed.

   *Gate:* all are done. No client data flows before this gate.
2. **One-branch pilot, notes-only.**
   - Measured against own baseline and the comparison branch.
   - Seeded-error test included.
   - Compliance samples Beacon drafts at a higher rate [PROPOSED: C1 sets the rate].

   *Gate:* primary metric passes, guardrails hold, eval-plan thresholds are met.
3. **Expand to several branches.** Include Boston and Phoenix plus branches with assistant-heavy workflows, once the assistant approval model is decided.

   *Gate:* results hold across branches, and cost at this volume is confirmed.
4. **General availability** for all advisors, with ongoing monitoring from the eval plan and quarterly adversarial tests. Account figures are considered only in a separate brief.

## Open questions and decisions

Due dates are [PROPOSED] and need confirmation by each owner.

| Item | Owner | Due | Status |
|---|---|---|---|
| Is drafting time the main cause of late follow-up, or are batching habit and scheduling? (CRM timing analysis, concierge pilot) | Product lead | 2026-10-30 [PROPOSED] | Open. Gates the build. |
| Does A2's "within a day" hold in CRM data, and do template users already meet the target? | Product lead | 2026-10-30 [PROPOSED] | Open |
| Pilot success threshold, pilot branch, comparison branch, timeline | VP of Wealth Technology | 2026-10-16 [PROPOSED] | Open |
| Vendor contract amendment from 30-day to zero prompt retention; confirm no training on firm data | Legal | Before Stage 1 [date OPEN] | Open. Blocker. |
| Are prompts, drafts and advisor edits records under 17a-4 and 4511? | Counsel | 2026-11-13 [PROPOSED] | Open |
| Confirm one-draft-per-meeting keeps output as correspondence under 2210; confirm Reg BI exposure is avoided by the no-recommendation rule | Counsel | 2026-11-13 [PROPOSED] | Open |
| What review evidence does compliance need? Can advisors override a phrase highlight, or must they edit? Sampling rate for pilot drafts. | Compliance principal | 2026-10-30 [PROPOSED] | Open |
| Does the sent email or the stored record disclose AI assistance? | Compliance principal plus counsel | 2026-11-13 [PROPOSED] | Open |
| In the assistant model, can the assistant edit, and must the advisor still approve? | Compliance principal | Before Stage 3 [PROPOSED] | Open. Assistant drafting is out of scope until decided. |
| Cost per draft and per advisor per month at pilot, 10x and firm-wide volume; gateway rate limits | Engineering lead | 2026-10-30 [PROPOSED] | Open |
| Write the eval plan: error taxonomy, thresholds for action-item recall, phrase-check recall and false alarms, seeded-error catch rate | Product lead with compliance principal | Before Stage 1 [PROPOSED] | Open |
| Do clients care about timing and content? (5 to 8 client interviews) | Product lead | 2026-11-13 [PROPOSED] | Open |
| How strong is the survey link between one-day follow-up and retention? | VP of Wealth Technology | 2026-10-30 [PROPOSED] | Open |
| Service-request data to check O1's "about a quarter missing details" estimate | Operations lead | 2026-10-30 [PROPOSED] | Open |
| Per-advisor opt-out setting and support channel for bad drafts | Product lead | Before Stage 2 [PROPOSED] | Open |
| Owner for tracking regulatory change affecting Beacon | Compliance principal | Before Stage 2 [PROPOSED] | Open |
| **Decided:** version 1 has no account figures, no auto-send, and no bulk or reusable drafts | VP of Wealth Technology | 2026-09-29 (PR-FAQ) | Decided |
