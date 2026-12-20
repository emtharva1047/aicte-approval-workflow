# Integrated AICTE Approval Workflow Automation

A production-oriented workflow, compliance-monitoring and alert-management system concept for supporting institutional approval processes.

> **Governance note:** This project is a workflow-support system. It does not independently grant, reject or alter statutory approvals. Authorised officials retain decision-making authority. Workflow stages, APH rules, permissions and integrations must be validated against applicable official sources and approved by the relevant stakeholders before production use.

## Project goals

- Manage institution profiles, applications and supporting evidence.
- Support configurable scrutiny, re-scrutiny, EVC and committee-stage workflows.
- Track undertakings, document validity, lease dates and compliance obligations.
- Calculate deadlines and support reminders, escalation and delivery tracking.
- Provide role-based dashboards, reports and traceable audit history.
- Maintain versioned, reviewable mappings to applicable APH and regulatory requirements.
- Integrate with external AICTE systems only through authorised, approved interfaces.

## Planned technology

- **Frontend:** React, TypeScript and Tailwind CSS
- **Backend:** Python and FastAPI
- **Database:** PostgreSQL
- **Persistence and migrations:** SQLAlchemy and Alembic
- **Testing:** Pytest and frontend test tooling
- **Delivery:** Docker, CI/CD, staging and monitored deployment

Technology choices may be refined during architecture review.

## Project status

This repository is at the requirements and discovery stage. The implementation roadmap targets 120 working days, with progress gated by reviewed requirements, working tests, security checks and stakeholder validation. A calendar target is not a guarantee of production approval.

## Documentation

- [Project overview and scope](docs/requirements/project-overview.md)
- [Proposed user roles and permissions](docs/requirements/user-roles.md)
- [Illustrative workflow requirements](docs/requirements/workflow-requirements.md)
- [Acceptance criteria](docs/requirements/acceptance-criteria.md)

## Development principles

1. Confirm applicable regulations and APH versions before encoding rules.
2. Keep workflow configuration separate from application code where practical.
3. Enforce least privilege and verify authorisation on the server.
4. Record security-relevant actions in an auditable history.
5. Treat uploaded evidence as sensitive data.
6. Test failure paths, retries, permissions and data integrity—not only happy paths.
7. Never claim an external integration is live until access and end-to-end behaviour are verified.

## Current limitations

No production integration, official AICTE connectivity, regulatory interpretation, security certification or deployment is implied by this repository. These require authorised access, stakeholder/legal confirmation and formal review.
