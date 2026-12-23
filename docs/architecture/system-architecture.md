# Initial system architecture

> Status: proposed architecture for design review. This is not a deployed system. Validate the design with technical, security and business stakeholders before implementation.

## 1. Architecture choice

Start with a **modular monolith**: one deployable FastAPI backend organised into clear business modules, backed by PostgreSQL. A modular monolith is easier for a beginner to build, test and operate than multiple microservices, while keeping module boundaries clear enough to split services later if measured needs justify it.

## 2. Logical components

- **React + TypeScript + Tailwind frontend:** user interface and role-aware navigation. The frontend is not a security boundary.
- **FastAPI API layer:** request validation, authentication, authorisation, orchestration and API documentation.
- **Application modules:** institutions, applications, workflow, scrutiny, EVC, evidence, compliance, notifications, reports and audit.
- **PostgreSQL:** transactional business records, workflow state, permissions and audit metadata.
- **Private object storage:** uploaded evidence files; store file metadata and opaque storage keys in PostgreSQL, not public file URLs.
- **Background worker and scheduler:** deadline evaluation, reminders, retries and report jobs. Jobs must be idempotent.
- **External adapters:** isolated clients for approved AICTE or other external interfaces. No scraping, browser automation or undocumented endpoint use.
- **Observability:** structured logs, metrics, traces and health checks with sensitive data redacted.

## 3. Proposed logical layout

```text
Browser
  |
  | HTTPS
  v
React web application
  |
  | HTTPS / JSON API
  v
FastAPI
  |-- Authentication and authorisation
  |-- Institutions and applications
  |-- Configurable workflow
  |-- Scrutiny and re-scrutiny
  |-- EVC and committee coordination
  |-- Evidence and compliance
  |-- SLA, notification and reporting
  |-- Audit and external adapters
  |
  +---- PostgreSQL
  +---- Private object storage
  +---- Background worker / scheduler
  +---- Approved external interfaces (only when authorised)
```

## 4. Key design rules

1. Enforce access on the backend for every object and operation; hiding a button in React is not authorisation.
2. Use database transactions for state transitions and related audit records.
3. Keep workflow definitions and approved regulatory rule versions separate from application code.
4. Keep files private; validate uploads, restrict size/type, scan where approved, and authorise every download.
5. Make background tasks safe to retry without duplicate side effects.
6. Use an outbox or equivalent durable pattern when a database change must trigger a notification.
7. Keep external system adapters isolated, with timeouts, retries, rate limits and audit records.
8. Do not store secrets in source control or frontend bundles.

## 5. Initial deployment environments

- Local development: synthetic data only.
- CI: automated tests and static checks, no production secrets.
- Staging: access-controlled environment using synthetic or approved masked data.
- Production: separate credentials, network boundaries, monitoring, backups and approved operational ownership.

## 6. Architecture decisions still open

- Approved hosting location and data-residency requirements.
- Object storage provider and encryption/key-management approach.
- Identity provider, MFA and account lifecycle.
- Notification providers and approved message content.
- Expected workload and performance targets.
- Retention, archival and deletion requirements.
- Authorised AICTE interface specifications and access conditions.

## 7. Architecture acceptance checks

- Every module has a defined owner and data boundary.
- Sensitive files cannot be accessed through public or guessable URLs.
- A workflow transition and its audit event commit atomically.
- Background retries do not duplicate reminders or state transitions.
- External integration failure does not corrupt local workflow state.
- Staging and production secrets are isolated.
