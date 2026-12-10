"""Main entry point for the Fiscoryn FastAPI application."""

from fastapi import FastAPI

from backend.app.api.v1.router import router

app = FastAPI(
    title="Fiscoryn API",
    description="AI-powered financial intelligence system.",
    version="0.1.0",
)

app.include_router(router)


@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
