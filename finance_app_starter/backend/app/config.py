from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    APP_NAME: str = "FinanceApp"
    SECRET_KEY: str = "change-me"
    JWT_EXPIRES_MIN: int = 60
    DATABASE_URL: str = "sqlite:///./finance.db"
    CORS_ORIGINS: str = "http://localhost:5173"
    LOG_LEVEL: str = "INFO"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

settings = Settings()
