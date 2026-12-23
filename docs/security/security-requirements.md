# Baseline application security requirements

These are engineering requirements for design and testing. They do not replace an organisation's security policy, legal obligations or an independent security assessment.

## Identity and access

- Authenticate every protected API request.
- Enforce role and record-level permissions on the backend.
- Deny by default and follow least privilege.
- Scope institution users to their own institution and staff to explicitly authorised assignments.
- Define secure password hashing, session/token expiry, revocation and account recovery.
- Evaluate MFA for privileged and sensitive accounts.
- Audit role grants, revocations and privileged actions.

## Application and API security

- Validate input with explicit schemas and size limits.
- Use parameterised queries/ORM APIs; never concatenate untrusted SQL.
- Apply safe output encoding and content security controls in the frontend.
- Protect cookie-based sessions against CSRF and configure secure cookie flags.
- Apply CORS allowlists, rate limits, request timeouts and security headers.
- Avoid returning stack traces, secrets or unnecessary personal data to clients.
- Use idempotency and concurrency controls for sensitive state-changing actions.

## Evidence and file security

- Store evidence in private object storage.
- Validate allowed file types using content inspection, not filename alone.
- Enforce upload size and count limits.
- Generate opaque storage keys; do not trust user-supplied paths.
- Scan files using an approved malware-scanning process before making them available.
- Authorise every preview and download; log access to sensitive evidence.
- Define retention, legal hold and secure deletion with the data owner.

## Data, secrets and audit

- Encrypt traffic in transit and sensitive data at rest.
- Keep secrets outside Git and frontend bundles; use managed secret storage.
- Use least-privilege database and service identities.
- Redact tokens, credentials, personal data and file contents from logs.
- Record important business and security actions with actor, timestamp, target and reason.
- Protect audit data against ordinary application updates and restrict audit access.

## Delivery and operations

- Run dependency, secret, static-analysis and container-image checks in CI.
- Pin and review dependencies; maintain a vulnerability remediation process.
- Separate development, CI, staging and production credentials.
- Back up databases and required evidence metadata; encrypt and isolate backups.
- Test restore procedures and record recovery objectives approved by owners.
- Monitor authentication failures, access denials, file scanning failures, queue backlogs and integration errors.
- Conduct independent security review and penetration testing before production release.

## Verification

Every requirement must have a test, review record or operational evidence item. Security acceptance is not achieved merely because an endpoint returns HTTP 200 or a scanner reports no findings.
