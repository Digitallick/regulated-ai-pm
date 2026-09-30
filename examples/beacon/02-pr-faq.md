# PR-FAQ: Beacon (post-meeting client follow-up emails)

**Date:** 2026-09-29 | **Owner:** VP of Wealth Technology | **Status:** Draft
**Artifacts used:** `product/beacon/01-discovery.md`, `examples/beacon/00-inputs/context.md`

## Outcome gate

| Question | Answer |
|---|---|
| Customer and problem | **Advisors** at Harborline Securities write a follow-up email to the client after every meeting. Today that means turning rough notes into something "a client can read" (A1), rewriting for 20 to 30 minutes to be sure the wording is allowed (A3), and remembering every item promised in the meeting (A1). So follow-ups get batched to Friday or slip by days. Some get flagged for forward-looking language, and some drop a promised item. **Clients** receive the email, but no client was interviewed. |
| Business goal and measure | Raise the share of client meetings followed up within one business day from 38% to 70% this year. Timely follow-up is linked to retention in the firm's client survey. Measured in CRM as the gap from meeting to follow-up sent. **Guardrail:** the compliance flag rate in weekly sampling stays at or below the 3.1% baseline. Owner: VP of Wealth Technology. |
| Why AI, and the simpler option rejected | Templates already exist (A2 uses personal Outlook templates). They make emails "sound like a robot" (A2), and they do not turn fragmentary notes into a readable email or pull out promised items. A compliance-approved phrase library (discovery O1/S2) addresses wording but not drafting time. A next-morning CRM nudge (O2/S2) addresses forgetting but not the work. Only a generated draft built from each meeting's own notes addresses drafting time, action items and personal tone together. **Caveat:** none of the simpler options has been tested. Discovery recommends testing the nudge and the phrase library alongside a concierge pilot. If either one closes the gap, it wins. |
| Why now | The goal is this year's target, with an owner. The firm already has an approved LLM vendor behind an internal gateway. Meeting notes already sit in the CRM. Blocker: legal requires zero prompt retention before any client data is sent, and the contract currently allows 30 days. |

## Press release

### Harborline advisors can now send a clear, compliant follow-up the same day as the meeting

**For Harborline advisors: a ready-to-edit follow-up email, including every item you promised, waiting for you as soon as you save your meeting notes.**

[City], [launch date, ASSUMPTION]. After every client meeting, a Harborline advisor has to turn rough notes into an email the client can read. It has to capture every promised form or transfer, and it has to avoid wording compliance will flag. That takes long enough that many advisors save follow-ups for the end of the week. Only 38% of meetings are followed up within one business day, and the median wait is two business days. Some advisors spend 20 to 30 minutes on a single email checking the wording. When a promised item is left out, the client waits for something that never arrives, and operations receives a request it cannot process.

Starting today, when an advisor saves meeting notes in the CRM, Beacon prepares a draft follow-up in the advisor's own voice. The draft lists every action item from the notes and what the client needs to provide for each one. It does not make statements about future returns, and it highlights any phrase in the advisor's edits that compliance commonly flags. The advisor reads the draft, edits it and approves it, and it is sent from the firm's email system like any other correspondence. Nothing goes to a client without the advisor's approval. This first version leaves account figures out of drafts.

"I used to write all my follow-ups on Friday. Now I fix a few lines right after the meeting and send it, and I know the forms I promised are in there," said a Harborline advisor. [ILLUSTRATIVE]

"Our clients tell us that hearing back quickly matters. Beacon lets advisors do that without cutting corners on what they are allowed to say," said the VP of Wealth Technology. [ILLUSTRATIVE]

Beacon is available in the CRM for advisors at participating branches. Save your meeting notes as usual and open the draft from the meeting record.

## External FAQ

The customer here is the advisor. Clients see only the email the advisor sends.

**What does it do, and what does it not do?**
It drafts a follow-up email from your saved meeting notes. It lists promised action items and what the client must provide, and it highlights phrasing that is commonly flagged, such as statements about future returns. It does not send anything by itself. It does not write about performance or predict returns. In this version it does not include account figures such as balances or holdings. It does not replace compliance review.

**What does it cost, and who can use it?**
There is no cost to advisors. It starts with advisors at pilot branches [which branches: OPEN, VP of Wealth Technology] and expands if the pilot meets its goals.

**What data does it use?**
Your meeting notes for that meeting. They go through the firm's approved AI provider under a contract that does not let the provider keep them. Your drafts and edits are kept according to the firm's record-keeping rules [OPEN: confirm with counsel].

**How do I turn it off?**
You can ignore the draft and write your own email as you do today. [OPEN: per-advisor opt-out setting, product lead]

**How do I get help or report a bad draft?**
Use the feedback control on the draft to report a problem. [OPEN: support channel, product lead]

## Internal FAQ

**What happens when the AI is wrong, and how will the user notice?**
The likely failures are: a promised item left out or invented; a detail misread from fragmentary or dictated notes; forward-looking or risky wording; the wrong client's details; and a tone that reads as robotic. The advisor sees every draft before sending, with the action-item list shown separately so it can be checked against the notes. The risky-phrase check covers wording. The risk C1 raised is that polished drafts get approved unread (N6), and that would hide all of these errors. So the pilot needs a seeded-error review test (discovery O4/S1): how many advisors catch a planted mistake. Leaving account figures out of version 1 removes the wrong-account-numbers failure A4 described. [OPEN: error taxonomy and thresholds in the eval plan, product lead]

**How does the user know which content the AI produced?**
The whole draft is AI-generated until the advisor edits it. The action-item list links each item to the line in the notes it came from. [OPEN: whether the sent email or the stored record marks AI origin and advisor edits, compliance principal plus counsel]

**What data does it use, where does it go, and who owns the output?**
Version 1 uses meeting notes and the client's name and contact details from the CRM. Account data is out of scope. Data goes through the internal gateway to the one approved LLM vendor. No client data is sent until the vendor contract moves from 30-day to zero prompt retention, as legal requires. The sent email is the advisor's correspondence, and the firm owns it as with any other email. [OPEN: whether prompts, drafts and edits are retained as records, counsel]

**Where does a human review or approve, and who?**
1. The advisor reads, edits and approves every draft before sending. There is no auto-send.
2. Compliance keeps its existing weekly sampling of sent correspondence under the firm's supervisory procedures.
[OPEN: in the assistant model (A4), whether the assistant can edit and the advisor must still approve, compliance principal] [OPEN: whether reviewers need evidence that the advisor actually reviewed a draft, such as time open or edits made, compliance principal]

**What does it cost per use at expected volume, and at ten times that?**
[OPEN: engineering lead.] The inputs give about 400 advisors and one advisor's volume (A1, about 14 meetings a week). They do not give firm-wide meeting volume or vendor pricing. Estimate cost per draft from vendor token pricing and typical note length, then multiply by CRM meeting counts.

**How will we measure success, and what result would make us stop?**
- **Primary:** the share of pilot advisors' meetings followed up within one business day, compared with their own baseline and with a comparison branch.
- **Guardrail:** the flag rate for pilot advisors' emails in compliance sampling stays at or below 3.1%.
- **Secondary:** promised items present in the email, measured by audit against notes, and the share of service requests missing details (O1's estimate is about a quarter).
- **Stop or pivot if any of these happens:**
  - The CRM timing analysis or the concierge pilot shows that drafting time is not what delays follow-up (for example, advisors who get a draft still send on Friday). Then stop the drafting build and test the nudge instead.
  - The pilot flag rate rises above 3.1%.
  - Pilot advisors show no meaningful gain in one-day follow-up over their baseline [threshold: ASSUMPTION, to be set before the pilot starts].

**Which regulations or policies apply?** (confirm with counsel, not legal advice)
- FINRA 2210: single-client emails are correspondence. A draft reused for more than 25 retail investors within 30 days may become retail communication.
- FINRA 3110(b)(4): supervisory review of correspondence.
- SEC 17a-4 and FINRA 4511: whether prompts, drafts and edits are records.
- Regulation S-P: client data sent to the vendor. Tied to the zero-retention requirement.
- Regulation Best Interest: may apply if a follow-up restates a recommendation.
- Firm policy: legal's zero-retention condition, and the single approved LLM vendor.

**What is the smallest version we could ship to learn?**
No software at first:
1. A CRM timing analysis comparing note-entry time with send time, and batching by weekday.
2. A two-week concierge pilot where staff hand-write drafts for 5 advisors, measuring time-to-send against their baseline.
3. Manual extraction of action items from 20 real notes, compared with what was emailed.
4. A phrase check run over last quarter's sampled emails, compared with compliance's decisions.

If these hold up, ship a notes-only drafting pilot to one branch with no account figures.

**What would have to be true, and what is the biggest risk?**
What would have to be true:
- Drafting time, not habit or scheduling, is what delays follow-up.
- Drafts from fragmentary notes are good enough to edit rather than rewrite.
- Advisors actually read drafts before approving.
- A phrase check catches forward-looking language with few false alarms.
- The vendor agrees to zero retention.

The biggest risk is the first assumption. A1 batches follow-ups on Friday out of habit, and A2 reports being fast already with templates. If faster drafts do not change when advisors sit down to write, Beacon cannot move 38% to 70%. The second biggest risk is that fast, polished drafts get approved unread and push the flag rate up.

**Dependencies, team and timeline**
- **Dependencies:** a zero-retention amendment to the vendor contract (legal); counsel's answers on records, 2210 and Reg S-P; CRM timing data; compliance sampling data and C1's time for the phrase check and review design; operations service-request data for the O3 baseline.
- **Owner:** VP of Wealth Technology.
- **Team and timeline:** not in the inputs. [OPEN: VP of Wealth Technology]

## Open questions

- Is drafting time the main cause of late follow-up, or are batching habit and scheduling? (product lead, via CRM timing analysis and concierge pilot)
- Do clients care about timing and content? No client has been interviewed. (product lead, 5 to 8 client interviews)
- How strong is the survey link between one-day follow-up and retention? (VP of Wealth Technology)
- Can the vendor contract move to zero prompt retention, and when? (legal)
- Are prompts, drafts and edits records under 17a-4 and 4511? At what reuse level does 2210 classification change? (counsel)
- What evidence of advisor review will compliance require? Who approves in the assistant model? (compliance principal)
- Do follow-ups need account figures at all, and how many clients have several accounts? (product lead, audit of 20 recent follow-ups)
- Does A2's "within a day" hold in CRM data, and do template users already meet the target? (product lead)
- Cost per draft at pilot volume and at ten times pilot volume. (engineering lead)
- Pilot branches, success threshold and timeline. (VP of Wealth Technology)
