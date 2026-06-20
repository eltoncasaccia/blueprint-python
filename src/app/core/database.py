"""Engine, sessão e Base declarativa do SQLAlchemy 2.0 (async)."""

from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from app.core.config import settings

engine = create_async_engine(settings.database_url, echo=False)
async_session = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    """Base declarativa para todos os modelos ORM."""


async def get_session() -> AsyncGenerator[AsyncSession]:
    """Dependência FastAPI que fornece uma sessão async por request."""
    async with async_session() as session:
        yield session
