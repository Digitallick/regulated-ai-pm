# Beacon: context

Everything in this folder is fictional: the firm, the people and the numbers.

**Firm:** Harborline Securities, a mid-size US broker-dealer (FINRA member, not an investment adviser), about 400 financial advisors across 30 branches, mostly retail clients.

**Product area:** the firm's in-house advisor CRM. Advisors log meeting notes there; client account data (holdings, recent transactions, open service requests) is available in the same system.

**Feature idea (Beacon):** after a client meeting, draft the follow-up email to the client from the advisor's meeting notes and the client's account data. The advisor edits and approves every draft before it is sent from the firm's email system.

**Business goal for the year:** raise the share of client meetings followed up within one business day from 38% to 70%, because timely follow-up is linked to client retention in the firm's own client survey. Owner: VP of Wealth Technology.

**Regulatory setting:** advisor emails to a single client are correspondence under FINRA Rule 2210 and are reviewed under the firm's risk-based supervisory procedures (FINRA 3110(b)(4)); emails are retained under SEC 17a-4 and FINRA 4511; customer data is covered by Regulation S-P. A compliance principal samples advisor correspondence weekly today.

**Constraints:** the firm uses one approved LLM vendor through an internal gateway; the vendor contract currently allows 30-day prompt retention and legal wants zero retention before any client data is sent.

**Baseline metrics (fictional, from the CRM, last two quarters):**
- Meetings followed up within one business day: 38%
- Median meeting-to-follow-up time: 2.0 business days
- Follow-up emails flagged in compliance sampling: 3.1% (most common reason: forward-looking language about returns)
