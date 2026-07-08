from datetime import datetime, timezone

from fastapi import APIRouter
from sqlalchemy import text

from app.config.db import SessionLocal
from app.config.redis import redis_client

router = APIRouter(tags=["Health"])


@router.get("/health")
def health():
    """
    Lightweight health check.
    Used by Docker, Kubernetes, load balancers, etc.
    """

    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@router.get("/health/detailed")
def detailed_health():

    response = {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "services": {},
    }

    # PostgreSQL
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        response["services"]["postgres"] = "healthy"

    except Exception as e:
        response["status"] = "unhealthy"
        response["services"]["postgres"] = str(e)

    finally:
        db.close()

    # Redis
    try:
        redis_client.ping()
        response["services"]["redis"] = "healthy"

    except Exception as e:
        response["status"] = "unhealthy"
        response["services"]["redis"] = str(e)

    return response