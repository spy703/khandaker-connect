from fastapi import FastAPI

from automation.app.config import settings

app = FastAPI(
    title="Khandaker Connect Automation",
    version="0.1.0",
    description="Approval-first automation backend for Khandaker Connect Service Hub.",
)


@app.get("/health", tags=["system"])
def health() -> dict[str, str | bool]:
    return {
        "status": "ok",
        "service": "khandaker-connect-automation",
        "environment": settings.app_env,
        "meta_configured": bool(settings.meta_app_id and settings.meta_page_id),
    }
