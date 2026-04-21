from app.services.health_service import get_health
from app.models.health_model import HealthResponse


def test_get_health_returns_ok_status():
    result = get_health()
    assert isinstance(result, HealthResponse)
    assert result.status == "ok"


def test_get_health_returns_version():
    result = get_health()
    assert result.version == "0.1.0"
