from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql://postgres:postgres@localhost:5432/postgres"
    kafka_bootstrap_servers: str = "localhost:9092"
    app_name: str = "Orders API"

    class Config:
        env_file = ".env"


settings = Settings()
