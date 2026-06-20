"""Configurações da aplicação, carregadas do ambiente (Pydantic Settings)."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8',
        extra='ignore',
    )

    environment: str = 'development'
    secret_key: str = 'change-me'
    database_url: str = 'postgresql+asyncpg://app:app@localhost:5432/app'
    redis_url: str = 'redis://localhost:6379/0'


@lru_cache
def get_settings() -> Settings:
    """Retorna as configurações (memoizadas) — fonte única de verdade."""
    return Settings()


settings = get_settings()
