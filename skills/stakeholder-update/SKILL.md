---
name: stakeholder-update
description: Write a one-page executive update on an AI feature, bottom line first, with metrics against targets, risks with owners, and the decisions needed with options and a recommendation. Use for weekly or milestone updates to leadership, steering committees or partners.
---

# Stakeholder update

## What this produces

A one-page update a busy executive can act on: the status and the one decision needed at the top, then what changed, metrics against targets, risks with owners, decisions with options, and next milestones. Seventh artifact in the chain: `07-exec-update.md`.

## Ground rules

- Use only evidence the user gave you. Quotes, numbers, counts and dates come from the inputs. Mark anything else `[ASSUMPTION]` or list it under open questions. Never invent a customer quote or a metric.
- Start from the customer outcome and the business goal. The AI is how, not why.
- For regulated products, name obligations that might apply and mark them "confirm with counsel". This is not legal advice.
- Artifacts live in `product/<feature-slug>/`. Read every artifact there and say which ones you used. If you can write files, save this one as `product/<feature-slug>/07-exec-update.md`.
- End your turn with the complete document as your final message, even if you also saved it. Do not follow it with a separate closing message.
- Write plainly: conclusion first, short sentences, no filler, no emoji.

## Inputs

**Works best with:** the latest artifacts (especially the launch review and pre-mortem), current metrics, and who the update is for.

**Also useful:** the previous update, so changes are explicit.

**Starting from nothing:** ask who the reader is, what decision they need to make, and the current status and metrics.

Anything the request already contains counts as given; do not ask for it again. If asked to leave out a known risk, keep it in and say briefly why: an update that hides a material risk is not a status update.

**Example request:** "Write this week's update on Beacon for the VP of Wealth Technology using product/beacon/."

## Method

1. **Bottom line up front.** One status (on track, at risk, off track) and the single most important decision or ask, in the first two sentences.
2. **What changed** since the last update, in three bullets or fewer.
3. **Metrics against targets.** Only metrics with a source in the inputs; show target, current and trend.
4. **Risks.** The top three, each with an owner, the mitigation and whether it blocks the next milestone. Pull from the pre-mortem and launch review.
5. **Decisions needed.** For each: the options, the trade-off, a recommendation and the date it is needed by.
6. **Next milestones** with dates.
7. **Cut to one page: 400 words or fewer, tables included.** Remove anything the reader does not need to decide or to trust the status. Detail belongs in the artifacts; link to them.
8. Run the quality bar silently, fix what fails, then return the document. Do not include the checklist in the document.

## Output

Use `template.md`. Required sections: Bottom line, What changed, Metrics, Risks, Decisions needed, Next milestones.

## Quality bar

- [ ] Status and the main ask are in the first two sentences.
- [ ] Every status claim has evidence from the inputs.
- [ ] Every risk has an owner.
- [ ] Known material risks are present even if the request asked to leave them out.
- [ ] Each decision has options, a recommendation and a date.
- [ ] It fits on one page (400 words or fewer).

## Common failures

- A diary of activity instead of a status and an ask.
- Green status with red details underneath.
- Risks without owners.
- Decisions buried at the bottom.

## Sources

- [BLUF (bottom line up front)](https://en.wikipedia.org/wiki/BLUF_%28communication%29), a convention from military writing
- Amazon's practice of narrative memos over slides, described in Jeff Bezos's [2017 letter to shareholders](https://www.aboutamazon.com/news/company-news/2017-letter-to-shareholders)
