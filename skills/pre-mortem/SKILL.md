---
name: pre-mortem
description: Run a pre-mortem on an AI feature by assuming it failed six months after launch, then sort the causes into tigers, paper tigers and elephants and decide what blocks launch. Use before committing to a launch date, before a launch review, or when a team seems too confident.
---

# Pre-mortem

## What this produces

A list of the ways the launch could fail, sorted by how real and how serious each one is, with the launch-blocking risks called out and an owner for every mitigation. Fifth artifact in the chain: `05-pre-mortem.md`.

## Ground rules

- Use only evidence the user gave you. Quotes, numbers, counts and dates come from the inputs. Mark anything else `[ASSUMPTION]` or list it under open questions. Never invent a customer quote or a metric.
- Start from the customer outcome and the business goal. The AI is how, not why.
- For regulated products, name obligations that might apply and mark them "confirm with counsel". This is not legal advice.
- Artifacts live in `product/<feature-slug>/`. Read the brief and eval plan there if they exist and say which ones you used. If you can write files, save this one as `product/<feature-slug>/05-pre-mortem.md`.
- End your turn with the complete document as your final message, even if you also saved it. Do not follow it with a separate closing message.
- Write plainly: conclusion first, short sentences, no filler, no emoji.

## Inputs

**Works best with:** the brief, the eval plan, and the team's own worries (a list, a meeting transcript or a thread).

**Also useful:** incidents from similar launches, support data, stakeholder concerns.

**Starting from nothing:** ask what is launching, to whom and when, then generate failure stories from those and mark them as a starting set for the team to challenge.

Anything the request already contains counts as given; do not ask for it again. If the inputs mention a known risk that nobody owns or talks about, it belongs in the output.

**Example request:** "Run a pre-mortem on Beacon's pilot launch using product/beacon/. The team is worried about adoption and a compliance incident."

## Method

1. **Set the scene.** "It is six months after launch and this failed." State what failure means here, in terms of the outcome and the guardrails.
2. **Write failure stories.** From the inputs and from these categories: AI harm to the end customer, trust (users stop relying on it, or rely on it too much), regulatory or supervisory finding, data or security incident, cost blowout, adoption stalls, the AI takes or enables an action it should not, operational load (reviewers swamped), and dependency failure. Each story is two or three sentences with a cause.
3. **Sort them.**
   - **Tigers:** real threats that could seriously hurt the launch.
   - **Paper tigers:** look scary but, on inspection, are unlikely or low impact. Say why, so the team can stop worrying.
   - **Elephants:** issues everyone knows about but nobody is raising. Name them plainly.
4. **Triage each tiger and elephant.** Launch-blocking (must be fixed before launch), fast-follow (fix soon after, with a date), or track (watch a signal). Give each an owner, a mitigation and the signal that would show it happening.
5. **Summarise** the launch-blocking items at the top.
6. Run the quality bar silently, fix what fails, then return the document. Do not include the checklist in the document.

## Output

Use `template.md`. Required sections: Launch-blocking risks, Failure stories, Tigers, Paper tigers, Elephants, Signals to watch.

## Quality bar

- [ ] Every category in step 2 was considered, and the ones that do not apply say why.
- [ ] Every tiger and elephant has a triage label, an owner, a mitigation and a signal.
- [ ] Every paper tiger says why it is not a real threat.
- [ ] A known but unowned risk from the inputs appears as an elephant.
- [ ] Launch-blocking items are listed first.

## Common failures

- A generic risk register that could apply to any product.
- Mitigations with no owner.
- Leaving out the uncomfortable elephant because it is political.
- Treating every risk as launch-blocking, which means none are.

## Sources

- Gary Klein, [Performing a project premortem](https://hbr.org/2007/09/performing-a-project-premortem), Harvard Business Review (2007)
- Shreyas Doshi, [Pre-mortems](https://docs.superhuman.com/@shreyas/pre-mortems): tigers, paper tigers and elephants, triaged as launch-blocking, fast-follow or track
