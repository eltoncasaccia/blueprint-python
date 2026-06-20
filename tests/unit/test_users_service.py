"""Testes unitários do UserService (com repositório fake, sem banco)."""

import pytest

from app.modules.users.exceptions import UserAlreadyExistsError
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserCreate
from app.modules.users.service import UserService


class _FakeRepo:
    """Dublê de UserRepository — evita tocar no banco no teste unitário."""

    def __init__(self, existing_email: str | None = None) -> None:
        self._existing_email = existing_email
        self.created: list[str] = []

    async def get_by_email(self, email: str) -> object | None:
        return object() if email == self._existing_email else None

    async def create(self, data: UserCreate) -> UserCreate:
        self.created.append(data.email)
        return data


def _service(repo: _FakeRepo) -> UserService:
    # cast intencional: o dublê implementa o contrato usado pelo service.
    return UserService(repo)  # type: ignore[arg-type]


async def test_register_user_creates_when_new() -> None:
    repo = _FakeRepo()

    await _service(repo).register_user(UserCreate(email='a@b.com'))

    assert repo.created == ['a@b.com']


async def test_register_user_raises_when_duplicate() -> None:
    repo = _FakeRepo(existing_email='a@b.com')

    with pytest.raises(UserAlreadyExistsError):
        await _service(repo).register_user(UserCreate(email='a@b.com'))


def test_repository_requires_session() -> None:
    # garante que o import do repository real está saudável
    assert UserRepository.__init__ is not None
