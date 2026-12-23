# Initial data flows and trust boundaries

> This is a design model. Confirm data classification, hosting, privacy and external-interface rules before processing real institutional data.

## 1. Main flows

### Institution application submission

1. Institution user signs in.
2. Browser sends an authenticated HTTPS request to FastAPI.
3. Backend checks identity, institution scope and permission.
4. Backend validates application fields and required evidence metadata.
5. Evidence bytes are uploaded through an authorised upload path to private object storage.
6. PostgreSQL stores application metadata, storage key, uploader and timestamps.
7. Backend records an audit event and returns the application state.

### Officer workflow action

1. Officer requests their permitted work queue.
2. Backend filters records by role, assignment and scope.
3. Officer submits a transition or review action with a reason where required.
4. Backend validates the configured transition and current record version.
5. A database transaction updates workflow state and inserts an audit event.
6. A durable notification/outbox record is created if follow-up work is required.
7. A worker delivers the notification and records attempts and outcomes.

### Deadline and reminder processing

1. Scheduler finds due obligations using approved, versioned rules.
2. Worker claims due jobs safely to avoid concurrent duplicate processing.
3. Worker creates a notification/outbox record using an idempotency key.
4. Delivery adapter sends through an approved provider.
5. Delivery status, retry count and error category are recorded.
6. Failed delivery is visible to operators; it does not mark the underlying obligation complete.

### External integration

1. A business-approved use case and official interface contract are documented.
2. Backend adapter authenticates using the approved method.
3. Request/response metadata is logged with secrets and personal data redacted.
4. Timeouts, errors and rate limits are handled explicitly.
5. External outcomes are reconciled and audited; no unapproved write is made to an external system.

## 2. Trust boundaries

- **TB-1: Browser to API.** Treat all client input as untrusted; use HTTPS, validation, CSRF protection where cookie-based sessions are used, and server-side authorisation.
- **TB-2: API to database.** Use least-privilege database credentials, parameterised ORM queries, transactions and encrypted connections where required.
- **TB-3: API/worker to object storage.** Restrict service identity and bucket/container permissions; never expose public evidence objects by default.
- **TB-4: Application to external provider.** Use approved endpoints, scoped credentials, outbound network controls and documented data-sharing approval.
- **TB-5: Operations and administrators.** Separate privileged access, require strong authentication and audit sensitive administrative actions.

## 3. Data classification (provisional)

| Data category | Examples | Initial handling |
|---|---|---|
| Public | Published public notices | Public only after source verification |
| Internal | Workflow configuration and operational metrics | Authenticated access |
| Confidential | Institution records, applications and officer notes | Role- and record-scoped access |
| Sensitive evidence | Identity, property, lease and institutional documents | Private storage, strict access, encryption and audited download |

Final classification, retention and privacy requirements must be approved by the organisation's data owner and legal/privacy reviewers.

## 4. Data-flow review questions

- What personal or confidential data is collected, and why?
- Which roles may view, download, export or correct each data category?
- Where are files stored, backed up and deleted?
- Which data leaves the system through email, SMS or external APIs?
- How are logs redacted to avoid leaking documents, tokens or personal details?
- How are access revocation and incident response handled?
