# Initial threat model (STRIDE)

> Initial design exercise, not a completed security assessment or certification. Revisit after implementation and before every production release.

## 1. Assets to protect

- Institution and application records.
- Uploaded evidence, undertakings and lease documents.
- User identities, sessions, credentials and role assignments.
- Workflow decisions, observations and audit history.
- Regulatory source documents and versioned rule configurations.
- Notification credentials, integration secrets and backups.

## 2. Threat actors and assumptions

Consider malicious external users, compromised institution accounts, compromised officer accounts, malicious insiders, compromised dependencies and accidental operator error. Assume browser requests, uploaded files and external responses can be malicious or malformed.

## 3. STRIDE review

| STRIDE category | Example threat | Initial mitigation and evidence needed |
|---|---|---|
| Spoofing | Attacker uses a stolen officer account | MFA where available, secure session handling, rate limits, account recovery controls and login alerts |
| Tampering | User changes application ID or workflow state in a request | Server-side object-level authorisation, transition validation, database constraints and audit events |
| Repudiation | User denies returning an application or changing evidence | Reliable actor/timestamp/reason audit records, protected log access and time synchronisation |
| Information disclosure | Institution downloads another institution's document | Record-level access checks on every download, private object storage and short-lived authorised access |
| Denial of service | Large uploads or repeated requests exhaust resources | Upload limits, rate limiting, quotas, timeouts, queue controls and monitoring |
| Elevation of privilege | Institution user assigns themselves officer permissions | Deny-by-default RBAC, privileged-action controls, separation of duties and permission-change audits |

## 4. Additional high-risk scenarios

- Malicious file upload, malware or parser vulnerability.
- Cross-site scripting or injection through application fields and officer comments.
- CSRF if browser sessions use cookies without appropriate protections.
- Insecure direct object references in APIs and file download routes.
- Duplicate or replayed workflow requests.
- Race conditions when two officers act on the same case.
- Notification abuse, accidental disclosure or delivery to a wrong recipient.
- Secret leakage in source code, logs, CI output or frontend bundles.
- Backup theft, ransomware or untested restoration.
- Dependency compromise and vulnerable container images.
- Incorrect or stale regulatory rules causing an invalid deadline or workflow path.

## 5. Priority controls to design in

1. Authentication and server-side authorisation, including object-level and tenant/institution scope checks.
2. Strong password hashing, MFA decision, session expiry, revocation and secure recovery.
3. Input validation, output encoding, parameterised queries and safe file processing.
4. Transactional workflow transitions, optimistic concurrency and immutable/append-only audit design.
5. Encryption in transit and at rest, with managed key access.
6. Secret management, dependency scanning, container scanning and protected CI.
7. Rate limits, upload limits, quotas and resilient background processing.
8. Backup isolation, restoration exercises and documented incident response.
9. Security logging, alerting and access reviews.
10. Independent security review and penetration testing before production.

## 6. Risk register starter

| Risk ID | Scenario | Likelihood | Impact | Owner | Treatment | Status |
|---|---|---|---|---|---|---|
| RISK-001 | Cross-institution record disclosure | To assess | High | Security lead | Object-level authorisation tests | Open |
| RISK-002 | Untrusted evidence upload | To assess | High | Backend lead | Upload controls and malware scanning | Open |
| RISK-003 | Incorrect regulatory rule | To assess | High | Policy owner | Source traceability and human approval | Open |
| RISK-004 | Duplicate workflow/alert action | To assess | Medium | Backend lead | Idempotency and transaction tests | Open |
| RISK-005 | Backup cannot be restored | To assess | High | Operations lead | Scheduled restore drills | Open |

## 7. Required review gates

- Technical design review.
- Data protection/privacy and legal review.
- Threat-model review by a qualified security reviewer.
- Security testing and remediation.
- Business-owner approval of workflow and decision authority.
- Operational sign-off for backup, recovery, monitoring and incident response.
