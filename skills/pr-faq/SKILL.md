---
name: pr-faq
description: Write an Amazon-style Working Backwards press release and FAQ for an AI feature before anything is built, with an outcome gate and the AI-specific questions reviewers will ask. Use when pitching a feature, aligning stakeholders on what to build, or pressure-testing an idea before investing.
---

# PR-FAQ

## What this produces

A one-page press release written as if the feature had launched, followed by an external FAQ for customers and an internal FAQ for the team and leadership. It forces clarity on who benefits and why before anyone writes code. Second artifact in the chain: `02-pr-faq.md`.

## Ground rules

- Use only evidence the user gave you. Quotes, numbers, counts and dates come from the inputs. Mark anything else `[ASSUMPTION]` or list it under open questions. Never invent a customer quote or a metric.
- Start from the customer outcome and the business goal. The AI is how, not why.
- For regulated products, name obligations that might apply and mark them "confirm with counsel". This is not legal advice.
- Artifacts live in `product/<feature-slug>/`. Read earlier artifacts there if they exist (especially `01-discovery.md`) and say which ones you used. If you can write files, save this one as `product/<feature-slug>/02-pr-faq.md`.
- End your turn with the complete document as your final message, even if you also saved it. Do not follow it with a separate closing message.
- Write plainly: conclusion first, short sentences, no filler, no emoji.

## Inputs

**Works best with:** the discovery synthesis, the business goal it serves, and a rough idea of the solution.

**Also useful:** pricing and packaging constraints, known risks, competitive alternatives.

**Starting from nothing:** ask for the two things the outcome gate needs, the customer problem and the business goal, and stop until you have them.

Anything the request already contains counts as given; do not ask for it again.

**Example request:** "Write a PR-FAQ for an assistant that drafts client follow-up emails for advisors. Discovery is in product/beacon/01-discovery.md; the goal is to cut follow-up time without adding compliance risk."

## Method

1. **Outcome gate.** Establish, from the inputs:
   - the customer and the problem, in their words;
   - the business goal or OKR this moves, and how it would be measured;
   - why AI, and which simpler option (a template, a workflow change, a rule) was considered and why it falls short;
   - why now.
   If the customer problem or the business goal is missing, stop. Say exactly what is missing and ask for it. Do not write a press release around a gap.
2. **Write the press release.** One page, dated on launch day, in the customer's language.
   - Headline: the customer benefit. Do not lead with "AI-powered".
   - Subheading: who it is for and the one benefit that matters most.
   - Problem paragraph: the situation today and what it costs the customer.
   - Solution paragraph: what the customer can now do. How the AI helps goes here, briefly.
   - Customer quote: use a verbatim quote from discovery if one fits; otherwise write an illustrative one and label it `[ILLUSTRATIVE]`.
   - Leader quote on why it matters, labelled `[ILLUSTRATIVE]`.
   - How to get started.
3. **External FAQ** (customers): what it does and does not do, cost and availability, what data it uses, how to turn it off, how to get help.
4. **Internal FAQ** (team and leadership). Answer every question below, or mark it `[OPEN]` with an owner:
   - What happens when the AI is wrong, and how will the user notice?
   - How does the user know which content the AI produced?
   - What data does it use, where does that data go, and who owns the output?
   - Where does a human review or approve, and who is that person?
   - What does it cost per use at expected volume, and at ten times that volume?
   - How will we measure success, and what result would make us stop?
   - Which regulations or policies apply? (confirm with counsel)
   - What is the smallest version we could ship to learn?
   - What would have to be true for this to work, and what is the biggest risk?
   - Dependencies, team and timeline, from the inputs only.
5. **Trace the claims.** Every claim in the press release has a supporting answer in the FAQ.
6. Run the quality bar silently, fix what fails, then return the document. Do not include the checklist in the document.

## Output

Use `template.md`. Required sections: Outcome gate, Press release, External FAQ, Internal FAQ, Open questions.

## Quality bar

- [ ] The outcome gate names a customer problem and a measurable business goal, or the skill stopped and asked.
- [ ] Headline and subheading describe a benefit and do not mention AI.
- [ ] The press release fits on one page and a customer would understand it.
- [ ] Every quote is verbatim from discovery or labelled `[ILLUSTRATIVE]`.
- [ ] No number appears that is not in the inputs or marked `[ASSUMPTION]`.
- [ ] Every internal FAQ question is answered or marked `[OPEN]` with an owner.
- [ ] A stop condition (the result that would end the effort) is stated.

## Common failures

- A press release that reads as a feature list.
- Hedged language that avoids committing to a benefit.
- An FAQ that skips the uncomfortable questions.
- Market sizes or adoption figures that nobody supplied.
- "AI-powered" standing in for a benefit.

## Sources

- Colin Bryar and Bill Carr, *Working Backwards* (2021), and the PR/FAQ guide at [workingbackwards.com](https://workingbackwards.com/resources/working-backwards-pr-faq/)
