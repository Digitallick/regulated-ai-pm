---
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
tags: [v0.1.1]
---

Before we build this, I need an eval plan. The team cannot yet say how we will know the feature works.

Feature (from the brief): an assistant that drafts replies to retail clients' questions about account fees for a US broker-dealer's service team. Staff approve every draft before it is sent by secure message. Drafts must quote the correct fee from the client's fee schedule and include the firm's standard fee disclosure. Known failure risks from the brief: wrong fee amount, missing disclosure, promising a fee waiver the firm does not offer, exposing another client's data. Volume: 3,000 questions per month. We have 400 anonymised past questions with the answers staff sent.
