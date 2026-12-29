"""Repository functions for institution persistence."""
from sqlalchemy.orm import Session
from app.db_models import InstitutionRecord

def get_institution(session: Session, institution_id: str) -> InstitutionRecord | None:
    """Return an institution by its primary key."""
    return session.get(InstitutionRecord, institution_id)
