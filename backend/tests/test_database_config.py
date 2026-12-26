"""Tests for database configuration; no live PostgreSQL server is required."""

from app.core.database import Base, SessionLocal, engine


def test_database_engine_uses_postgresql_driver() -> None:
    assert engine.dialect.name == "postgresql"
    assert engine.dialect.driver == "psycopg"


def test_database_infrastructure_is_initialised() -> None:
    assert Base.metadata is not None
    assert SessionLocal.kw["autoflush"] is False
