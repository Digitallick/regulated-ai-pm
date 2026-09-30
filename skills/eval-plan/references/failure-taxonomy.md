# Failure categories for LLM features

Use these as prompts while doing error analysis. Name categories after what you actually see in your traces, in your product's language. "Wrong account balance quoted" is more useful than "factual error".

| Family | What it looks like | Typical grader |
|---|---|---|
| Grounding | Claims not supported by the source or data given; invented figures | code check on figures, LLM judge on claims |
| Omission | Leaves out something the user needed (a caveat, an action item, a required disclosure) | code check for required items, LLM judge |
| Instruction following | Ignores format, length, audience or explicit user instructions | code check, LLM judge |
| Tone and norms | Wrong register for the setting, overfamiliar, pushy | LLM judge, human sample |
| Compliance wording | Promissory or exaggerated claims, missing disclaimers, unbalanced risk | code check on terms, human review for S4 |
| Personal data | Exposes data the recipient should not see, or data the model should not have used | code check on patterns, access tests |
| Retrieval | Pulled the wrong record, stale data, wrong client | code check on ids and dates |
| Tool or action | Took an action it should not have, or with wrong parameters | code check, human approval gate |
| Robustness | Follows instructions hidden in inputs; breaks on unusual input | adversarial test set |
| Operations | Too slow, too expensive, times out | monitoring |
