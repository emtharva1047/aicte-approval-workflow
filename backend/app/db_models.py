"""Initial SQLAlchemy persistence models for institutions and applications.

These tables support local workflow records; they do not represent official
AICTE portal records or statutory decisions.
"""
from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class InstitutionRecord(Base):
    """Institution master record."""

    __tablename__ = "institutions"
    __table_args__ = (
        CheckConstraint("length(trim(name)) > 0", name="ck_institutions_name_nonempty"),
    )

    institution_id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(250), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    applications: Mapped[list["ApplicationRecord"]] = relationship(
        back_populates="institution"
    )


class ApplicationRecord(Base):
    """Application record linked to exactly one institution."""

    __tablename__ = "applications"
    __table_args__ = (
        CheckConstraint(
            "status IN ('draft', 'submitted', 'under_scrutiny', "
            "'correction_required', 'closed')",
            name="ck_applications_status",
        ),
        CheckConstraint(
            "length(trim(application_category)) > 0",
            name="ck_applications_category_nonempty",
        ),
    )

    application_id: Mapped[str] = mapped_column(String(36), primary_key=True)
    institution_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("institutions.institution_id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    application_category: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(
        String(40), nullable=False, default="draft", server_default="draft"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    institution: Mapped[InstitutionRecord] = relationship(
        back_populates="applications"
    )
