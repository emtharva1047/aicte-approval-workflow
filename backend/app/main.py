"""FastAPI application entry point."""

from fastapi import FastAPI

app = FastAPI(
    title="AICTE Approval Workflow API",
    version="0.1.0",
    description=(
        "Workflow-support API. It does not independently grant or reject "
        "statutory approvals."
    ),
)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    """Return process-level liveness; dependency health is checked separately."""
    return {
        "status": "ok",
        "service": "aicte-approval-workflow",
    }
