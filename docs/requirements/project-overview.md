# Project overview

## Problem statement

Approval-related work can involve multiple actors, application stages, evidence documents, deadlines and compliance obligations. This project aims to provide one traceable system for managing those records and supporting timely action.

## Objectives

1. Maintain institution and application records.
2. Represent configurable workflow stages and authorised hand-offs.
3. Track evidence, undertakings and validity dates.
4. Surface upcoming and overdue obligations.
5. Provide role-scoped work queues, dashboards and reports.
6. Preserve an audit history for important actions and decisions.

## In scope

- Institution and application registration.
- Configurable scrutiny and re-scrutiny stages.
- EVC scheduling and evidence capture.
- Committee-stage workflow support.
- Document and undertaking validity tracking.
- Notifications, reminders and escalation records.
- Role-based access, reporting and audit history.
- Versioned compliance-rule configuration.

## Out of scope until separately authorised

- Automatically granting or rejecting statutory approvals.
- Scraping, bypassing or automating access to restricted government systems.
- Treating unverified assumptions as official AICTE policy.
- Production deployment without security, privacy, operational and stakeholder approval.

## Primary stakeholders

Institution users, scrutiny officers, re-scrutiny officers, EVC coordinators and members, authorised committee users, system administrators, auditors and operational/security reviewers. Exact official roles and permissions remain to be validated.

## Success measures

- Each application has a clear current stage and responsible role.
- Authorised transitions record actor, timestamp and reason.
- Expiring evidence and deadlines are visible before they become overdue.
- Access checks prevent users from viewing or changing unauthorised records.
- Automated tests cover critical workflow, permission and alert behaviour.
- Staging release has documented monitoring, backup and recovery procedures.

## Assumptions and open questions

- Confirm the applicable Approval Process Handbook (APH) editions and relevant circulars.
- Confirm official stage names, decision points, timelines and exceptions.
- Confirm data classification, retention, hosting and privacy requirements.
- Confirm whether approved APIs or other integration mechanisms exist.
- Obtain stakeholder sign-off before implementing regulatory rules.
