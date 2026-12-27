"""Metadata tests for the initial relational schema.

These tests do not require a running PostgreSQL server.
"""
from app.core.database import Base
from app.db_models import ApplicationRecord, InstitutionRecord


def test_initial_tables_are_registered() -> None:
    assert set(Base.metadata.tables) >= {"institutions", "applications"}


def test_application_has_institution_foreign_key() -> None:
    table = ApplicationRecord.__table__
    foreign_keys = list(table.c.institution_id.foreign_keys)

    assert len(foreign_keys) == 1
    assert foreign_keys[0].target_fullname == "institutions.institution_id"
    assert foreign_keys[0].ondelete == "RESTRICT"


def test_primary_keys_and_required_fields_are_defined() -> None:
    assert InstitutionRecord.__table__.c.institution_id.primary_key
    assert ApplicationRecord.__table__.c.application_id.primary_key
    assert not ApplicationRecord.__table__.c.institution_id.nullable
    assert not ApplicationRecord.__table__.c.status.nullable


def test_application_status_constraint_exists() -> None:
    constraint_names = {
        constraint.name for constraint in ApplicationRecord.__table__.constraints
    }
    assert "ck_applications_status" in constraint_names
