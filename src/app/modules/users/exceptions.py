"""Exceções do domínio de usuários."""

from app.shared.exceptions import AppError


class UserAlreadyExistsError(AppError):
    """Usuário com o e-mail informado já existe."""
