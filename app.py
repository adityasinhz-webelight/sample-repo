from fastapi import FastAPI
from fastapi.responses import RedirectResponse


def check_db():
    """Simulate database connectivity check."""
    try:
        # Placeholder for actual DB check
        return True
    except Exception:
        return False


def check_cache():
    """Simulate cache connectivity check."""
    try:
        # Placeholder for actual cache check
        return True
    except Exception:
        return False


app = FastAPI(title="Sample Project")


@app.get("/")
def root():
    return RedirectResponse("/docs")


@app.get("/health")
def health():
    checks = {
        "status": "healthy",
        "database": check_db(),
        "cache": check_cache(),
    }
    overall = "healthy" if all(checks.values()) else "degraded"
    return {"status": overall, "checks": checks}
