"""Environment-based application settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings; secrets are supplied through the environment."""

    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/aicte_workflow"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
