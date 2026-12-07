# US wealth management: obligations to check

A starting map for AI features at US broker-dealers and investment advisers. It is not legal advice and it is not complete. Confirm every item with counsel and compliance before relying on it.

## First, the firm type

- **Broker-dealer** (FINRA member): FINRA rules and SEC Exchange Act rules apply.
- **Registered investment adviser (RIA):** Investment Advisers Act rules apply, including the SEC Marketing Rule.
- **Dual registrant:** both sets may apply depending on the capacity in which the person acts.

## Communications with the public (broker-dealers)

- **FINRA Rule 2210.** Classify the output: *correspondence* (to 25 or fewer retail investors within 30 days), *retail communication* (more than 25 retail investors within 30 days), or *institutional communication*. Content standards in 2210(d) apply to all: fair and balanced, no false, exaggerated, promissory or misleading claims.
  - A single advisor email to one client is usually correspondence. A template or campaign sent to many retail clients can become a retail communication that needs principal pre-approval.
- **FINRA Rule 3110.** Supervision. Correspondence is reviewed under the firm's risk-based review procedures (3110(b)(4)); an advisor approving their own draft is not supervisory review.

## Recommendations

- **Regulation Best Interest** (broker-dealers, retail customers): if the output contains a recommendation, the care, disclosure, conflict of interest and compliance obligations apply.
- **Fiduciary duty** (RIAs) for advice to clients.

## Records

- **SEC Rule 17a-4 and FINRA Rule 4511** (broker-dealers): business communications must be retained and retrievable. Decide, with counsel, whether prompts, drafts and model outputs are books and records. Retention alone is not the whole electronic-storage rule.
- **How electronic records are stored (Rule 17a-4(f)(2)(i)).** When a broker-dealer keeps required records on an electronic recordkeeping system, the rule gives two ways to preserve them. The audit-trail alternative is to preserve a record for the duration of its applicable retention period with a complete time-stamped audit trail of creation, modification and deletion, including who made the change when that applies, and enough to recreate the original record if it is modified or deleted. The other is to preserve the records exclusively in a non-rewriteable, non-erasable format (often called WORM, write once, read many). A chat log, a prompt store, or a vendor's default history is not automatically either standard. Confirm with counsel and records management which standard the firm uses, and whether prompts, drafts and outputs are in it.
- **Advisers Act Rule 204-2** (RIAs): books and records, including certain communications. The WORM and audit-trail standard above is the broker-dealer electronic-storage rule. Do not assume it is the RIA standard.

## Customer data

- **Regulation S-P:** safeguarding customer information, disposal, and incident response and customer notification requirements.
- State privacy laws and contractual limits with data vendors.

## Advertising (RIAs)

- **SEC Marketing Rule, Rule 206(4)-1:** substantiation, testimonials and endorsements, performance presentation.

## Guidance on AI

- **FINRA Regulatory Notice 24-09** reminds firms that existing rules apply to generative AI, including supervision, communications and recordkeeping.

## Out of scope

- **SR 11-7 (model risk management) is out of scope for this map.** It is Federal Reserve guidance, issued jointly with the OCC, for banking organizations. It is not a broker-dealer or adviser rule. Ask counsel if the firm is a bank, a bank affiliate, or otherwise expected to follow bank model-risk guidance.

## Questions to take to compliance

1. Which communication category will the output fall into, and can that change with volume?
2. Who reviews what, when, and how is the review evidenced?
3. Which artifacts are records, where are they retained, and are they in WORM storage or in the audit-trail alternative?
4. Does any output amount to a recommendation?
5. What customer data leaves the firm's systems, and under which agreement?
