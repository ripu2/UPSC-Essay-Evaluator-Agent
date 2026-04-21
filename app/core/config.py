from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "upsc-essay-evaluator"
    app_version: str = "0.1.0"
    log_level: str = "INFO"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()
