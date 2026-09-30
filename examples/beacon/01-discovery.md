# Discovery synthesis: Beacon (post-meeting client follow-up emails)

**Date:** 2026-09-29 | **Sources:** 6 interviews (4 advisors, 1 compliance principal, 1 operations lead) | **Outcome:** Raise the share of client meetings followed up within one business day from 38% to 70% (owner: VP of Wealth Technology)
**Artifacts used:** `examples/beacon/00-inputs/interviews.md`, `examples/beacon/00-inputs/context.md`. No earlier files in `product/beacon/`.

## Summary

The strongest need is not writing speed. It is advisors' uncertainty about what they are allowed to say. That uncertainty slows drafting and still produces compliance flags (Strong: A2, A3, C1, plus the 3.1% flag rate in the baseline). Slow drafting and batching is the need that fits the outcome most directly. It rests on advisors only (Moderate), but the CRM baseline backs it up (median 2.0 business days). Promised action items that go missing from follow-ups is the most severe issue: it caused a client complaint and it creates incomplete service requests. It rests on 2 sources, so it is Weak. Beacon's central bet is that drafting time is what delays follow-up. A1 batches follow-ups on Fridays out of habit, so that bet is untested. Test it with CRM timing data and a concierge pilot before building. Talk to clients as well: none were interviewed.

## Sources

| ID | Role | Segment | Date | Format |
|---|---|---|---|---|
| A1 | Advisor | Boston branch, ~14 client meetings/week | 2026-08-11 | Interview notes |
| A2 | Advisor | Boston branch, uses personal Outlook templates | 2026-08-12 | Interview notes |
| A3 | Advisor | Phoenix branch, newer (2 years) | 2026-08-13 | Interview notes, plus 3 sent follow-ups shown |
| A4 | Advisor | Phoenix branch, uses an assistant | 2026-08-14 | Interview notes |
| C1 | Compliance principal | Head office | 2026-08-18 | Interview notes |
| O1 | Operations lead | Head office, service requests | 2026-08-19 | Interview notes |

**Coverage gaps:**
- **Clients.** Nobody interviewed a client, though the client is who receives the email and whose retention is the reason for the goal.
- **Advisor assistants.** At least one advisor (A4) delegates follow-ups entirely to an assistant.
- **Branch managers** and anyone accountable for the 38% metric.
- **Branch spread.** Only 2 of 30 branches were covered.
- **Advisor volume.** No low-volume advisors, and no advisors known to be in the 38% who follow up on time, apart from A2 by self-report.
- **Legal / privacy.** The vendor retention constraint in `context.md` comes from legal, but legal was not interviewed.

## Needs

### N1. Advisors fear compliant-sounding wording is out of reach, so they slow down or get flagged

**Job story:** When I write to a client after a meeting, I want to know my wording stays within what I am allowed to say, so I can send it without rewriting it or getting flagged.

**Pains and workarounds:**
- A3 spends 20 to 30 minutes per follow-up rewriting to be sure the wording is compliant. A3 asked whether a tool would know what is not allowed.
- A2 was flagged by compliance for saying a fund "should recover by spring". A2 now avoids writing about performance.
- C1 says the most common problem in sampled correspondence is forward-looking statements about returns and missing risk context.
- The baseline agrees: 3.1% of follow-ups are flagged in sampling, and forward-looking language about returns is the most common reason (`context.md`).

**Evidence:** Strong (3 sources: A2, A3, C1; roles: advisor, compliance principal; behaviour observed: yes. A3 described a rewriting routine and showed sent emails, and A2 was flagged in the past. The CRM flag data corroborates.)

**Verbatim:** "should recover by spring" (A2, the language compliance flagged)

### N2. Turning meeting fragments into a client-ready email takes long enough that follow-ups get batched or slip

**Job story:** When I finish a client meeting with only rough notes, I want to turn them into a readable email quickly, so I can follow up while the meeting is fresh instead of days later.

**Pains and workarounds:**
- A1 keeps bullet fragments and writes the whole week's follow-ups on Friday afternoon. Some slip to Monday. A1 says the hard part is turning fragments into something a client can read.
- Two of A3's three follow-ups shown from last week were sent three days after the meeting.
- A4 dictates notes, and an assistant writes the emails (delegation workaround).
- A2 pastes details into personal Outlook templates (template workaround).
- The baseline agrees: median meeting-to-follow-up time is 2.0 business days, and 38% of meetings are followed up within one business day (`context.md`).

**Evidence:** Moderate (4 sources: A1, A2, A3, A4; role: advisor only; behaviour observed: yes). It is Moderate, not Strong, because all sources share one role. The CRM baseline supports it quantitatively.

### N3. Action items promised in the meeting get lost or arrive without the detail needed to act on them

**Job story:** When I promise a client something in a meeting (a form, a transfer, an address change), I want the follow-up to capture exactly what was promised and what the client must provide, so nothing is dropped and the request can be processed first time.

**Pains and workarounds:**
- A1 says remembering which action items were promised is part of the hard part. Last month a client complained that a promised beneficiary form never arrived. The form was in A1's notes but not in the email.
- O1 says about a quarter of the service requests O1 receives are missing details. O1 traces this to vague follow-up emails. This causal link is O1's inference and has not been verified.

**Evidence:** Weak (2 sources: A1, O1; roles: advisor, operations lead; behaviour observed: yes. A1 reported a specific incident and O1 handles the requests.) Severity is high despite the weak rating.

### N4. Advisors cannot trust client numbers in an email unless they can see where each number came from

**Job story:** When a follow-up includes account figures for a client with several accounts, I want to see which account each number came from, so I can catch errors before the client does.

**Pains and workarounds:** A4's assistant sometimes pulls the wrong account's numbers when a client has several accounts. A4 would not trust a tool that fills in numbers without showing the source of each one.

**Evidence:** Weak (1 source: A4; role: advisor; behaviour observed: yes, the assistant's errors were reported secondhand)

### N5. Templated follow-ups read as impersonal

**Job story:** When I send a follow-up, I want it to sound like me, so the client reads it as personal attention rather than a form letter.

**Pains and workarounds:** A2's templates make A2's emails "sound like a robot". A1 wants something "a client can read" rather than fragments. That is about readability more than tone, so it only partly supports this need.

**Evidence:** Weak (2 sources, one of them partial: A2, A1; role: advisor only; behaviour observed: yes, A2 uses templates)

**Verbatim:** "sound like a robot" (A2)

### N6. Supervisors need confidence that advisors actually reviewed what they send and that the right records exist

**Job story:** When I sample advisor correspondence, I want to know each email was read and owned by the advisor and that its history is retained, so I can supervise it and meet recordkeeping obligations.

**Pains and workarounds:**
- C1 worries that polished drafts will be approved without being read.
- C1 wants to know whether drafts, edits and prompts would be kept as records.
- C1 notes that one draft sent to many clients may no longer be correspondence.

**Evidence:** Weak (1 source: C1; role: compliance principal; behaviour observed: no, these are concerns about a future tool). Treat this as a launch constraint, not a demand signal.

**Possible obligations (confirm with counsel, not legal advice):**
- **FINRA 2210.** A communication distributed to more than 25 retail investors within 30 days may count as retail communication rather than correspondence, which changes approval requirements.
- **FINRA 3110(b)(4).** Supervisory review of correspondence.
- **SEC 17a-4 and FINRA 4511.** Whether drafts, prompts and advisor edits are records that must be retained.
- **Regulation S-P.** Client data sent to the LLM vendor. This connects to legal's zero-retention requirement versus the current 30-day vendor retention.
- **Regulation Best Interest.** May apply where a follow-up restates a recommendation.

## Contradictions and outliers

- **A2 says most follow-ups go out within a day.** That contradicts N2 and is self-reported, not checked against CRM data. A2 may already solve speed with templates, at the cost of tone (N5). If so, faster drafting is not the only route to the outcome.
- **The speed goal pulls against review.** The business goal rewards speed. C1 fears fast, polished drafts will be approved unread. A3's 20 to 30 minutes is spent on the review that C1 wants to keep. A tool that cuts that time by skipping review could raise the 3.1% flag rate.
- **The feature idea pulls account data into drafts, but advisors are wary of it.** A2 does not want anything that writes about performance. A4 distrusts auto-filled numbers. So the two advisors most exposed to data errors or flags push back on the part of Beacon that uses account data.
- **A1's delay may be habit, not drafting difficulty.** A1 batches all follow-ups on Friday. A faster draft may not change when A1 sits down to write.
- **Some reactions may have been prompted.** A3 ("whether a tool would know...") and A4 ("would not trust a tool...") respond to a tool. The notes suggest the interviewer mentioned one. Treat these as reactions to a pitch, not as evidence of demand.
- **O1's "about a quarter" is O1's estimate** and O1's own attribution to vague emails. Service-request data could confirm or refute it.

## Opportunity solution tree

```
Outcome: share of client meetings followed up within one business day, 38% -> 70%
         (guardrail: compliance flag rate in sampling stays at or below 3.1%)
├── O1: Advisors are unsure what wording is allowed, so they rewrite slowly or get flagged (N1)
│   ├── S1: Drafts never include performance or forward-looking statements; a pre-send check flags risky phrases
│   │   └── Riskiest assumption (feasibility/compliance): a check can catch forward-looking language
│   │       with useful recall and few false alarms. Cheapest test: run a phrase check over last
│   │       quarter's sampled emails (flagged and unflagged) and compare to compliance's decisions.
│   └── S2: A compliance-approved library of phrasing for common follow-up topics (no AI)
│       └── Riskiest assumption (usability): advisors will use it and it will not read as robotic (N5).
│           Cheapest test: C1 writes 10 snippets; A3 and one other advisor use them for two weeks;
│           measure time per follow-up.
├── O2: Turning fragments into a readable email takes long enough that follow-ups batch or slip (N2)
│   ├── S1: Draft the follow-up from CRM notes as soon as notes are saved; advisor edits and approves
│   │   └── Riskiest assumption (desirability/viability): drafting time, not habit or scheduling, is
│   │       what delays follow-up. Cheapest test: from CRM data, compare note-entry time to email-send
│   │       time; then a two-week concierge pilot where staff hand-write drafts for 5 advisors and
│   │       time-to-send is measured against their baseline.
│   └── S2: Next-morning CRM nudge listing meetings still missing a follow-up
│       └── Riskiest assumption (desirability): a reminder changes batching behaviour. Cheapest test:
│           turn the nudge on for one branch for two weeks and compare against a similar branch.
├── O3: Promised action items get dropped or reach operations without needed details (N3)
│   ├── S1: Pull action items and service requests from notes into a checklist in the draft,
│   │       including what the client must provide
│   │   └── Riskiest assumption (feasibility): fragmentary or dictated notes contain enough detail
│   │       to extract items reliably. Cheapest test: manually extract action items from 20 real
│   │       meeting notes and compare against what was emailed and what reached operations.
│   └── S2: A structured "promised items" field in the CRM meeting note
│       └── Riskiest assumption (usability): advisors fill it in consistently. Cheapest test: add the
│           field for one branch and check completion after two weeks.
└── O4: Advisors cannot verify which account a number came from (N4)
    ├── S1: Every figure in a draft links to its source account and record
    │   └── Riskiest assumption (usability): advisors check the links rather than approving on sight
    │       (ties to N6). Cheapest test: prototype review with 5 advisors, one seeded wrong number,
    │       count how many catch it.
    └── S2: Version 1 leaves account figures out of drafts entirely
        └── Riskiest assumption (desirability): follow-ups rarely need figures. Cheapest test: audit
            20 recent follow-ups for how many contain account figures.
```

N6 (supervision and records) is not an opportunity to optimise. It is a precondition. Every branch above needs answers on record retention, review evidence and vendor data retention before client data reaches the LLM.

## Priorities

| Opportunity | Evidence | Reach and frequency | Severity | Fit with outcome | Rank and why |
|---|---|---|---|---|---|
| O1: wording uncertainty (N1) | Strong (3 sources, 2 roles, behaviour) | Every follow-up. Worst for newer advisors (A3) | Flags, supervisory risk, 20 to 30 min per email | High. Delays sending, and it is the guardrail metric | **1.** Best-evidenced need. It drives delay (A3) and flags (A2, C1). Any drafting tool fails if it raises the flag rate |
| O2: slow drafting / batching (N2) | Moderate (4 sources, advisors only), backed by CRM baseline | All advisors, ~14 meetings/week for A1 | Delay of days, not harm | Direct: this is the metric | **2.** Most direct fit, but it is unproven that drafting time is the bottleneck (A1's habit, A2's counterexample). Test before building |
| O3: dropped action items (N3) | Weak (2 sources, 2 roles) | Unknown. O1 estimates ~25% of requests are incomplete | High: client complaint, rework in operations | Indirect. Better content, not faster sending | **3.** Weak evidence but high severity and two roles. The extraction test is cheap |
| O4: number provenance (N4) | Weak (1 source) | Clients with several accounts; share unknown | High if a wrong figure reaches a client | Low. It enables trust but does not speed follow-up | **4.** Single source. Matters mainly because Beacon plans to use account data. S2 (no figures in version 1) may remove it |

## Next research

- **Clients (5 to 8, including clients with several accounts).** Ask: tell me about the last follow-up you got after a meeting. When did it arrive, what did you do with it, and what was missing? This closes the biggest gap: whether timing and content matter to the people whose retention is the goal.
- **CRM timing analysis (no interviews needed).** Measure the gap between note entry and email send, and how often follow-ups are batched by weekday. This checks the riskiest assumption behind O2, and checks A2's self-reported speed.
- **4 to 6 more advisors from other branches.** Include on-time advisors and low-volume advisors. Ask them to walk through the last follow-up they sent, from notes to send. This tests whether N2 and N1 hold beyond Boston and Phoenix.
- **2 to 3 advisor assistants.** Ask how they build a follow-up from dictated notes and how they pick which account's numbers to use. This covers the delegation workflow and N4.
- **Operations service-request data.** Pull the share of requests missing details and link them to follow-up emails where possible. This checks O1's estimate and the causal link for N3.
- **Compliance sampling data (C1).** Get a breakdown of flag reasons and whether flags cluster by advisor tenure. This tests whether newer advisors carry most of N1.
- **Counsel.** Ask the recordkeeping, 2210 classification, Reg S-P and vendor retention questions under N6.

## Open questions

- Is drafting time the main cause of late follow-up, or are batching habit and scheduling? The answer decides whether Beacon can move 38% to 70%.
- How strong is the link between one-day follow-up and retention in the firm's client survey? `context.md` says the two are linked but gives no effect size.
- Do follow-ups need account figures at all? How many clients have several accounts?
- What share of advisors use assistants? In that model, who would review a Beacon draft?
- Are prompts, drafts and advisor edits records under 17a-4 and 4511? (Confirm with counsel.)
- At what point does reuse of a draft across clients turn correspondence into retail communication under 2210? (Confirm with counsel.)
- Can the vendor contract move from 30-day to zero prompt retention? Legal requires that before any client data is sent.
- Does A2's "most follow-ups within a day" hold in CRM data? If it does, do template users already meet the target?
