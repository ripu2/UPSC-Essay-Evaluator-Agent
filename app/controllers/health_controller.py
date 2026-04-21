from fastapi import APIRouter
from app.core.logger import get_logger
from app.models.health_model import HealthResponse
from app.services.health_service import get_health

logger = get_logger(__name__)
router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    logger.info("Health check requested")
    return get_health()
