"""Initial institution and application schema."""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "institutions",
        sa.Column("institution_id", sa.String(length=36), primary_key=True),
        sa.Column("name", sa.String(length=250), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.CheckConstraint("length(trim(name)) > 0", name="ck_institutions_name_nonempty"),
    )
    op.create_table(
        "applications",
        sa.Column("application_id", sa.String(length=36), primary_key=True),
        sa.Column("institution_id", sa.String(length=36), nullable=False),
        sa.Column("application_category", sa.String(length=100), nullable=False),
        sa.Column("status", sa.String(length=40), server_default="draft", nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.CheckConstraint("status IN ('draft', 'submitted', 'under_scrutiny', 'correction_required', 'closed')", name="ck_applications_status"),
        sa.CheckConstraint("length(trim(application_category)) > 0", name="ck_applications_category_nonempty"),
        sa.ForeignKeyConstraint(["institution_id"], ["institutions.institution_id"], name="fk_applications_institution_id_institutions", ondelete="RESTRICT"),
    )
    op.create_index("ix_applications_institution_id", "applications", ["institution_id"])


def downgrade() -> None:
    op.drop_index("ix_applications_institution_id", table_name="applications")
    op.drop_table("applications")
    op.drop_table("institutions")
