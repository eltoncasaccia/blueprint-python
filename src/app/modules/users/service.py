"""Regras de negócio de usuários (sem conhecer FastAPI nem SQL)."""

from app.modules.users.exceptions import UserAlreadyExistsError
from app.modules.users.models import User
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserCreate


class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    async def register_user(self, data: UserCreate) -> User:
        existing = await self.repository.get_by_email(data.email)
        if existing is not None:
            raise UserAlreadyExistsError
        return await self.repository.create(data)
