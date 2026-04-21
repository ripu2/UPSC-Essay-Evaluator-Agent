from app.core.config import settings
from app.models.health_model import HealthResponse


def get_health() -> HealthResponse:
    return HealthResponse(status="ok", version=settings.app_version)
