# Backend

Initial FastAPI foundation for the AICTE workflow-support system.

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)

## Setup

From this directory:

```bash
uv sync --dev
```

## Run locally

```bash
uv run fastapi dev app/main.py
```

Open:

- Health endpoint: http://127.0.0.1:8000/health
- Interactive API docs: http://127.0.0.1:8000/docs

## Run tests

```bash
uv run pytest
```

The health endpoint currently reports application-process liveness only. It does not verify PostgreSQL, file storage, queues or external integrations.

Do not put production secrets in source control. Environment-specific configuration and database connectivity will be introduced in subsequent milestones.
