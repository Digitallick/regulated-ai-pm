# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.1] - 2026-12-07

### Added

- Regression eval cases for each miss in the v0.1.0 run (job stories, evidence roles, update length, bottom line, metrics, tiger fields, launch-blocking order, release-gate signer and rollback, launch conditions).
- Three should-not-invoke cases: an earnings press release, an office-move note, and a login-page QA plan.
- A recordkeeping paragraph in the US wealth-management map: SEC Rule 17a-4 electronic storage is either WORM (non-rewriteable, non-erasable) or the audit-trail alternative.
- A line that SR 11-7 (model risk management) is out of scope for that map.
- This changelog.

### Changed

- Eval prompts are natural requests. They no longer tell the model which skill to invoke. Each skill grader matches the skill name.
- `examples/beacon/07-exec-update.md` rewritten by hand under the 400-word cap.
- `examples/beacon/06-launch-readiness.md` treats data and IP policy as blocking when customer data would leave the firm. The unmet blocking count is seven.
- Plugin version is 0.1.1, so `claude plugin update` can see the change.
- CI installs Claude Code 2.1.332, the npm `stable` release on 2026-12-07 (was 2.1.285). `latest` that day was 2.1.337.
- `evals/RESULTS.md` marks the paid 3-trial rerun as needing explicit confirmation, records a lower-cost variant, and lists the zero-cost checks that were run. The paid eval was not run.

## [0.1.0] - 2026-09-29

### Added

- Initial plugin: seven skills, from discovery synthesis through the stakeholder update.
- Beacon, a fictional broker-dealer example that ends in a NO-GO launch review.
- An eval suite with a happy path and a trap for each skill, and the first measured run in `evals/RESULTS.md`.
- Structural checks in `scripts/check_skills.py`, unit tests, and GitHub Actions CI.
