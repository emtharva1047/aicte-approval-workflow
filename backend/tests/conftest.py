"""Test-only environment defaults set before application modules are imported."""
import os

os.environ.setdefault(
    "DATABASE_URL",
    "postgresql+psycopg://test_user:test_password@localhost:5432/test_database",
)
