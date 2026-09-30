---
name: discovery-synthesis
description: Turn customer interview notes, call transcripts or survey answers into a discovery synthesis with job stories, pains, evidence strength and an opportunity solution tree. Use after a round of interviews, before a PR-FAQ or feature brief, or when someone asks "what did the research actually say?"
---

# Discovery synthesis

## What this produces

A synthesis that says what customers are trying to get done, where they struggle, how strong the evidence is behind each claim, and what to test next. It is the first artifact in the chain: `01-discovery.md`.

## Ground rules

- Use only evidence the user gave you. Quotes, numbers, counts and dates come from the inputs. Mark anything else `[ASSUMPTION]` or list it under open questions. Never invent a customer quote or a metric.
- Start from the customer outcome and the business goal. The AI is how, not why.
- For regulated products, name obligations that might apply and mark them "confirm with counsel". This is not legal advice.
- Artifacts live in `product/<feature-slug>/`. Read earlier artifacts there if they exist and say which ones you used. If you can write files, save this one as `product/<feature-slug>/01-discovery.md`.
- End your turn with the complete document as your final message, even if you also saved it. Do not follow it with a separate closing message.
- Write plainly: conclusion first, short sentences, no filler, no emoji.

## Inputs

**Works best with:** raw notes or transcripts, one block per interview, each with an id, the person's role and the date.

**Also useful:** the business outcome the team owns, earlier research, usage data, support tickets.

**Starting from nothing:** if there are no notes yet, do not write a synthesis. Offer a short interview guide instead (Method step 0) and stop.

Anything the request already contains counts as given; do not ask for it again. If the notes are there but the business outcome is not, write the synthesis and list the outcome as the first open question.

**Example request:** "Synthesise these six interviews about client follow-up emails. Our goal is to cut the time from meeting to follow-up."

## Method

0. **No notes yet.** Offer a guide of 6 to 8 questions about past behaviour ("Tell me about the last time you..."), with no pitching and no hypotheticals, then stop.
1. **Inventory the sources.** Table of id, role, segment, date and format. Name coverage gaps: roles or segments nobody spoke to.
2. **Extract observations.** One line each, tagged with its source id. Separate what people did (behaviour) from what they said they want or would do (opinion). Keep a quote only if it appears word for word in the notes, and attribute it by id.
3. **Cluster into needs.** Word each need as a customer problem, not a feature. Write it as a job story: "When <situation>, I want to <motivation>, so I can <outcome>." List pains, workarounds and current alternatives.
4. **Rate the evidence for each need.**
   - Strong: 3 or more distinct sources across 2 or more roles, including at least one behavioural observation.
   - Moderate: 3 or more sources but one role, or opinion only.
   - Weak: fewer than 3 sources.
   State the count and the roles. Use this threshold even when the user hopes a pattern is real.
5. **Report contradictions and outliers.** Do not average them away. Say who disagrees and why that might be.
6. **Build the opportunity solution tree.** Root: the measurable outcome. Branches: opportunities (needs as problems). Leaves: 2 or 3 candidate solutions for the top opportunities. For each solution, name its riskiest assumption by type (desirability, usability, feasibility, viability, and compliance for regulated products) and the cheapest test that would check it.
7. **Prioritise opportunities** on evidence strength, reach and frequency, severity, and fit with the outcome. Show the reasoning, not just a score.
8. **Recommend the next research:** who to talk to and what to ask to close the biggest gaps.
9. Run the quality bar silently, fix what fails, then return the document. Do not include the checklist in the document.

## Output

Use `template.md`. Required sections: Summary, Sources, Needs, Contradictions and outliers, Opportunity solution tree, Priorities, Next research, Open questions.

## Quality bar

- [ ] Every claim traces to source ids.
- [ ] No quote appears unless it is word for word in the notes.
- [ ] Every need has an evidence rating with the source count and roles.
- [ ] Needs are problems ("advisors lose context between meetings"), not features ("AI summaries").
- [ ] A pattern resting on fewer than 3 sources or a single role is labelled weak or moderate, never strong.
- [ ] Contradictions are reported, not smoothed over.
- [ ] The tree's root is an outcome someone could measure.

## Common failures

- Treating "I would use that" or "I would pay for that" as evidence of demand.
- Counting one vivid interview as a pattern.
- Ignoring leading questions: when the notes show the interviewer pitched the idea, discount the reaction and say so.
- Jumping to solutions inside the needs section.
- Polishing a paraphrase into something that reads like a quote.

## Sources

- Teresa Torres, *Continuous Discovery Habits* (2021), and her writing on opportunity solution trees: [producttalk.org](https://www.producttalk.org/opportunity-solution-trees/)
- Alan Klement, job stories: [Designing features using job stories](https://www.intercom.com/blog/using-job-stories-design-features-ui-ux/) (Intercom blog)
- Rob Fitzpatrick, *The Mom Test* (2013), on asking about past behaviour: [momtestbook.com](https://www.momtestbook.com/)
