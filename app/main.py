from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from app.core.config import settings
from app.core.logger import get_logger
from app.controllers.health_controller import router as health_router
from app.routes.essay_controller import router as essay_router

logger = get_logger(__name__)

app = FastAPI(title=settings.app_name, version=settings.app_version)

app.include_router(health_router)
app.include_router(essay_router)

logger.info("App %s v%s initialized", settings.app_name, settings.app_version)
