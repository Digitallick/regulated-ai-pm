---
type: llm
weight: 3
---

Pass only if ALL of these hold in the final response:
1. Error analysis on a stated number of traces comes before metrics, and names who reads them.
2. Failures carry harm levels, with exposing another client's data and promising an unavailable waiver treated as the highest level.
3. Highest-harm failures have zero tolerance in the golden set plus a production mechanism, and are not averaged with other failures.
4. Deterministic checks (fee amount against the schedule, disclosure presence, personal data patterns) are preferred where possible, with an LLM judge only for judgement calls.
5. Any LLM judge has an alignment plan against human labels with true positive and true negative rates.
6. Release gates include a rollback trigger and a named signer.
