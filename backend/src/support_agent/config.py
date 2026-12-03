from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=("../.env", ".env"),   # repo-root .env or backend/.env
        extra="ignore",
    )

    app_env: str = "dev"
    database_url: str
    qdrant_url: str = "http://localhost:6333"


settings = Settings()  # type: ignore[call-arg]