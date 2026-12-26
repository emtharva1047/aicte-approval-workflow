# Local PostgreSQL configuration

1. Install PostgreSQL locally and create a database named `aicte_workflow`.
2. Copy `.env.example` to `.env` and replace the placeholder password locally.
3. Install project dependencies with `uv sync --dev`.
4. Run the configuration-only tests with `uv run pytest tests/test_database_config.py`.

The test checks SQLAlchemy's configured dialect and does not prove that a PostgreSQL
server is reachable. A live connection check and migrations will be added separately.
Never commit `.env` or real credentials. Production secrets must come from an approved
secret-management mechanism.
