from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=("../.env", ".env"),
        extra="ignore",
    )

    app_env: str = "dev"
    database_url: str = "postgresql+asyncpg://support:support@localhost:5432/support"
    qdrant_url: str = "http://localhost:6333"


settings = Settings()  # type: ignore[call-arg]