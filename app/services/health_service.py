from app.core.config import settings
from app.core.logger import get_logger
from app.models.health_model import HealthResponse

logger = get_logger(__name__)


def get_health() -> HealthResponse:
    logger.debug("Building health response for version %s", settings.app_version)
    return HealthResponse(status="ok", version=settings.app_version)
