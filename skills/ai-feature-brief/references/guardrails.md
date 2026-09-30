# Guardrails in five areas

A guardrail is a mechanism with an owner, not an intention. For each area, write what the mechanism is, who owns it, and how you will know it works.

## 1. Security

- Access to prompts, outputs and logs is limited by role.
- Inputs from outside the user's control (emails, documents, web content) are treated as untrusted; instructions inside them are not followed.
- Adversarial testing (prompt injection, data extraction) happens before launch and on a schedule after.
- Real-time monitoring and alerting exist for abuse patterns.

## 2. Intellectual property

- Who owns AI-generated output is written down, including output built from third-party data.
- Licensed or copyrighted source material is used within its terms, and outputs do not reproduce it wholesale.
- Vendor terms on training with customer data are known and acceptable.

## 3. Data policy

- Only the data the feature needs is sent to the model (minimisation).
- Retention periods for prompts, outputs and logs are set and enforced.
- Sensitive data is masked or excluded where possible, and access leaves an audit trail.
- Users are told what data is used, in plain words.

## 4. Regulatory compliance

- The obligations that apply are listed (see `regulatory-map.md` for US wealth management) and confirmed with counsel.
- Privacy by design: consent, anonymisation and opt-out where required.
- Records needed for supervision and audit are kept for the required period.
- Someone owns tracking regulatory change for this feature.

## 5. Trust

- Users can see what the AI produced and why (sources, inputs).
- Human review sits where the stakes are high, with a named role, a trigger and a time budget.
- The AI supports people in trust-critical moments rather than replacing them.
- Outputs are checked for bias and unfair treatment on a schedule.
- Content that people value because a human wrote it keeps its provenance visible.
