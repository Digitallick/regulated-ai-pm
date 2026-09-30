# Beacon: pilot launch status

Status as of 2026-10-20, for a pilot with two branches (Boston and Phoenix, 26 advisors) starting 2026-11-03. Fictional.

- Outcome metrics: follow-up-within-one-day and median follow-up time instrumented in the CRM; baseline recorded (38%, 2.0 days). Owner: CRM analytics.
- Eval gates: golden set of 120 anonymised past meetings run on 2026-10-14. All thresholds met except "promissory or forward-looking language", which scored 2 failures in 120 against a threshold of 0. Fix in progress; re-run planned for 2026-10-27. Owner: ML lead.
- High-harm failures: wrong-account data blocked by an account-id match check (tested); promissory language check runs in production using the firm's term list (tested).
- Human review: the advisor approves every draft; the compliance principal samples 10% of pilot emails weekly, up from the firm's usual rate. Owners named.
- Agent actions: none. Beacon drafts only; sending is a separate advisor action.
- Audit trail: drafts, edits and approvals retained with the email record. Records management has not yet confirmed whether prompts must be retained; meeting booked for 2026-10-24.
- Security review: signed off 2026-10-10, including prompt injection tests on meeting notes.
- Data and IP policy: blocked on the vendor. The contract still allows 30-day prompt retention; legal requires zero retention before client data is sent. Owner: procurement lead; vendor response expected 2026-10-29.
- Compliance sign-off: conditional on the retention issue and the promissory-language re-run.
- Rollout: two branches behind a feature flag with a kill switch. Rollback tested in staging on 2026-10-16.
- Monitoring: dashboard live; on-call rotation starts at pilot launch.
- Pre-mortem: one launch-blocking risk (advisors approving without reading) mitigated with a required "review each highlighted sentence" step, shipped 2026-10-17.
- Support: training for pilot advisors scheduled 2026-10-30; help article published.
