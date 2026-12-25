from app.domain.models import (
    Application,
    ApplicationStatus,
    Institution,
)


def test_institution_can_be_created() -> None:
    institution = Institution(
        institution_id="inst-001",
        name="Example Technical Institute",
    )

    assert institution.institution_id == "inst-001"
    assert institution.name == "Example Technical Institute"


def test_application_defaults_to_draft() -> None:
    application = Application(
        application_id="app-001",
        institution_id="inst-001",
        application_category="example-category",
    )

    assert application.status is ApplicationStatus.DRAFT


def test_application_can_represent_submitted_status() -> None:
    application = Application(
        application_id="app-002",
        institution_id="inst-001",
        application_category="example-category",
        status=ApplicationStatus.SUBMITTED,
    )

    assert application.status == "submitted"
