# Proposed user roles and access boundaries

> These are initial software-design roles, not a claim about official AICTE designations or delegated powers. Validate the role model with authorised stakeholders before implementation.

| Proposed role | Intended software responsibilities | Key restrictions |
|---|---|---|
| Institution user | Maintain own institution profile, create applications, upload evidence, respond to queries | Must not access another institution's private records |
| Scrutiny officer | Review assigned applications, record observations, request corrections, recommend next workflow step | Cannot perform actions outside assigned scope or grant final statutory approval unless separately authorised |
| Re-scrutiny officer | Review submitted corrections and record findings | Access limited to assigned re-scrutiny work |
| EVC coordinator | Coordinate committee/visit scheduling and logistics | Scheduling access does not imply authority to decide an application |
| EVC member | View assigned visit material and submit authorised observations | Limited to assigned cases and permitted evidence |
| Committee user | Review cases and record outcomes within formally delegated permissions | No permission beyond the user's documented delegation |
| System administrator | Manage accounts, technical configuration and operational settings | Administrative access must not silently alter statutory decisions |
| Auditor | Read permitted records, event history and reports | Read-only by default; sensitive fields remain access-controlled |

## Authorisation principles

- Deny access by default; grant the minimum permissions needed.
- Enforce permissions on the backend for every protected operation.
- Scope institution users to their own institution and officers to assigned or authorised work.
- Separate technical administration from business decision authority.
- Record privileged actions and permission changes in an audit trail.
- Review and test both allowed and denied access paths.

## Permission matrix to validate

Before coding, stakeholders must approve a detailed matrix covering view, create, edit, submit, assign, return for correction, record observations, schedule, reschedule, close a stage, export and administer. Do not infer statutory authority from a job title.
