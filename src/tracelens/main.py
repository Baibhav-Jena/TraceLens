"""Minimal TraceLens API application."""

from fastapi import FastAPI

app = FastAPI(title="TraceLens API", version="0.1.0")


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    """Report that the API process is responding."""
    return {"status": "ok"}
