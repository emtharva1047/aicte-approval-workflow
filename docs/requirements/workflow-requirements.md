# Illustrative application workflow requirements

> This is a discovery model only. It is not an authoritative statement of AICTE procedure. Replace or amend it after reviewing the applicable official APH, circulars and stakeholder-approved process maps.

## Candidate high-level flow

Institution prepares application and evidence
→ institution submits application
→ authorised scrutiny queue
→ scrutiny review
→ correction requested OR scrutiny completed
→ institution submits corrections, where applicable
→ authorised re-scrutiny
→ EVC scheduling and visit/evidence stage, where applicable
→ authorised committee-stage review, where applicable
→ authorised human decision and recorded outcome.

Not every application necessarily follows every stage. Applicability, sequence, parallel work, exceptions, service timelines and decision authority must be confirmed.

## Functional requirements

1. Every application has a unique identifier, institution link, application type, status and timestamps.
2. A stage transition is allowed only when the configured transition and actor permissions permit it.
3. A return-for-correction action records a reason and makes the required response visible to the institution.
4. Re-submission links the response and replacement evidence to the earlier request.
5. EVC scheduling records the schedule, participants, status and any rescheduling reason.
6. Evidence records include document type, owner, upload metadata, validity dates where relevant and review status.
7. Deadline calculations use approved, versioned rules and record the rule version used.
8. Notifications have delivery status and retry history; a failed notification must not silently mark a task complete.
9. Important actions create append-only audit events with actor, timestamp, action, target and relevant reason.
10. Final statutory outcomes are entered or confirmed only by an appropriately authorised human.

## Workflow safety and integrity

- Prevent invalid or unauthorised transitions on the server.
- Use transactions for multi-record state changes.
- Protect against duplicate submissions and repeated notification jobs.
- Preserve prior evidence and decision history; do not silently overwrite records.
- Provide a documented correction path for erroneous data.
- Treat uploaded files as untrusted input and apply approved file security controls.

## Open questions

- What are the official stages and exact names for each application category?
- Which stages are conditional, parallel or repeatable?
- What are the authoritative deadlines, pause rules and extension rules?
- Who may assign, return, recommend, record or approve at each stage?
- What are the rules for EVC composition, scheduling and rescheduling?
- What records must be retained, for how long, and who may access them?
