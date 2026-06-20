"""Persistência e queries de usuário (todo o SQL vive aqui)."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.users.models import User
from app.modules.users.schemas import UserCreate


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def create(self, data: UserCreate) -> User:
        user = User(email=data.email)
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
