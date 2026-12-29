"""Unit tests for institution service transaction handling."""
from unittest.mock import MagicMock
import pytest
from app.db_models import InstitutionRecord
from app.services.institution_service import create_institution, find_institution

def test_create_institution_commits_and_refreshes() -> None:
    session = MagicMock()
    record = create_institution(session, institution_id="inst-test-001", name="Example Institute")
    assert isinstance(record, InstitutionRecord)
    assert record.institution_id == "inst-test-001"
    session.add.assert_called_once_with(record)
    session.commit.assert_called_once()
    session.refresh.assert_called_once_with(record)
    session.rollback.assert_not_called()

def test_create_institution_rolls_back_on_commit_error() -> None:
    session = MagicMock()
    session.commit.side_effect = RuntimeError("database unavailable")
    with pytest.raises(RuntimeError, match="database unavailable"):
        create_institution(session, institution_id="inst-test-002", name="Example Institute")
    session.rollback.assert_called_once()

def test_find_institution_delegates_to_session_lookup() -> None:
    session = MagicMock()
    expected = InstitutionRecord(institution_id="inst-test-003", name="Example Institute")
    session.get.return_value = expected
    result = find_institution(session, "inst-test-003")
    assert result is expected
    session.get.assert_called_once_with(InstitutionRecord, "inst-test-003")
