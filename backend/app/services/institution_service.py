"""Application services for institution operations."""
from sqlalchemy.orm import Session
from app.db_models import InstitutionRecord
from app.repositories.institutions import get_institution

def create_institution(session: Session, *, institution_id: str, name: str) -> InstitutionRecord:
    """Create an institution in one transaction."""
    record = InstitutionRecord(institution_id=institution_id, name=name)
    try:
        session.add(record)
        session.commit()
        session.refresh(record)
        return record
    except Exception:
        session.rollback()
        raise

def find_institution(session: Session, institution_id: str) -> InstitutionRecord | None:
    """Look up an institution without changing database state."""
    return get_institution(session, institution_id)
