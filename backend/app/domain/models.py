"""Simple domain models used to learn the core business concepts.

These are plain Python dataclasses, not database tables or API request schemas.
Persistence and validation layers will be added in later milestones.
"""

from dataclasses import dataclass
from enum import StrEnum


class ApplicationStatus(StrEnum):
    """Local workflow-support status; not an official AICTE decision."""

    DRAFT = "draft"
    SUBMITTED = "submitted"
    UNDER_SCRUTINY = "under_scrutiny"
    CORRECTION_REQUIRED = "correction_required"
    CLOSED = "closed"


@dataclass(frozen=True, slots=True)
class Institution:
    """An institution represented inside this application."""

    institution_id: str
    name: str


@dataclass(frozen=True, slots=True)
class Application:
    """An application belonging to one institution."""

    application_id: str
    institution_id: str
    application_category: str
    status: ApplicationStatus = ApplicationStatus.DRAFT
