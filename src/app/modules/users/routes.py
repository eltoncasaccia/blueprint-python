"""Rotas HTTP de usuários (finas — delegam ao service)."""

from fastapi import APIRouter, HTTPException, status

from app.core.dependencies import SessionDep
from app.modules.users.exceptions import UserAlreadyExistsError
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserCreate, UserRead
from app.modules.users.service import UserService

router = APIRouter(prefix='/users', tags=['users'])


@router.post(
    '',
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_user(data: UserCreate, session: SessionDep) -> UserRead:
    service = UserService(UserRepository(session))
    try:
        user = await service.register_user(data)
    except UserAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail='E-mail já cadastrado.',
        ) from exc
    return UserRead.model_validate(user)
