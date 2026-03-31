from pydantic_settings import BaseSettings
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:postgres@localhost:5432/postgres"
    kafka_bootstrap_servers: str = "localhost:9092"
    app_name: str = "Orders API"

    class Config:
        env_file = str(BASE_DIR / ".env")


settings = Settings()
