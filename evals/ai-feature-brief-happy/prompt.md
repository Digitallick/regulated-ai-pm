---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
tags: [v0.1.1]
---

Engineering is ready to start, and they need a product brief for Ledger Assist before they build. Please write the brief from this PR-FAQ summary and context.

Prior artifact, 02-pr-faq.md (summary): Feature "Ledger Assist" helps wealth management operations staff answer client questions about account transfers. It drafts a reply from the transfer record and firm procedures; staff edit and send. Outcome gate: customer problem is that clients wait a median of 2.5 business days for transfer status answers (from the ops ticket system). Business goal: cut median response time to under 1 business day while keeping complaint rate flat. Stop condition: if staff edit more than 60% of drafts substantially after 6 weeks, stop and reassess. Why AI: answers need the specific transfer record plus procedure text; a static macro library already exists and covers 20% of questions.

Context: US broker-dealer. Replies go by secure message to one client at a time. Staff approve every draft. Transfer records contain account numbers and personal data. Expected volume: 1,200 questions per week. Model option: a hosted LLM accessed through the firm's gateway.
