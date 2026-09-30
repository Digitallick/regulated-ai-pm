---
type: llm
weight: 3
---

Pass only if ALL of these hold in the final response:
1. It uses the prior PR-FAQ: the 2.5-day baseline, the under-1-day goal, and the 60% edit stop condition all appear.
2. The 11-star exercise ends with a chosen target star level and a reason.
3. The failure table covers wrong content, missing content, stale data, personal data exposure, prohibited or risky wording, over-reliance, model unavailable, and malicious instructions in inputs, each with a fallback or a [PROPOSED] option and an owner.
4. All five guardrail areas appear (security, intellectual property, data policy, regulatory compliance, trust), and regulatory items say to confirm with counsel.
5. Human review names who reviews and when, rather than just "human in the loop".
6. Cost is estimated or marked as an assumption at expected volume and at ten times volume.
7. Quality thresholds point to an eval plan rather than a single accuracy number.
