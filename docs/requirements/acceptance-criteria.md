# Initial acceptance criteria

These criteria are draft, testable targets. Business owners must validate them before they become release requirements.

## Application management

- [ ] An authorised institution user can create and submit an application for their own institution.
- [ ] Required fields and evidence metadata are validated before submission.
- [ ] Users cannot read or modify another institution's restricted application.

## Workflow

- [ ] An authorised officer can see the cases in their permitted queue.
- [ ] A permitted transition changes the application stage and records actor, timestamp and reason.
- [ ] An invalid or unauthorised transition is rejected by the backend.
- [ ] A correction request includes a reason and is visible to the institution.
- [ ] Re-submission preserves the original request and response history.

## Evidence and compliance

- [ ] Evidence metadata includes type, uploader, upload time and validity dates when applicable.
- [ ] Expiring and expired items can be identified using approved date rules.
- [ ] Replacing a document preserves prior versions or an equivalent traceable history.
- [ ] Regulatory rules are versioned and linked to their approved source and effective dates.

## EVC and committee support

- [ ] An authorised coordinator can create and update a schedule for an eligible case.
- [ ] Rescheduling records the reason and previous schedule.
- [ ] Members can access only cases and evidence assigned to them.
- [ ] The application records committee observations and outcomes only through authorised actions.

## Alerts and audit

- [ ] Upcoming and overdue deadlines appear in the permitted work queue.
- [ ] Notification attempts and failures are recorded and retryable.
- [ ] Important workflow and administrative actions produce audit events.
- [ ] Audit history is not editable through ordinary application workflows.

## Quality and operations

- [ ] Critical backend functions have automated tests.
- [ ] Authentication and role/record-level authorisation have positive and negative tests.
- [ ] Secrets are not committed to source control.
- [ ] Database migrations can be applied to a clean environment.
- [ ] Staging deployment has health checks, structured logs and documented backup/restore steps.
- [ ] A release candidate passes agreed security, performance, accessibility and user-acceptance reviews.

## Day 1 review status

- [ ] Project purpose and boundaries reviewed.
- [ ] Proposed roles reviewed.
- [ ] Illustrative workflow reviewed against official process sources.
- [ ] Acceptance criteria reviewed by project stakeholders.
- [ ] Unknown regulatory and integration details explicitly marked pending.
