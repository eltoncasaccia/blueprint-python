"""Utilitários de segurança: hashing de senha e JWT.

Conforme CLAUDE.md §8, use algoritmos modernos e libs mantidas. Instale-as no
projeto e implemente os contratos abaixo:
    uv add pwdlib[argon2] pyjwt
"""

from __future__ import annotations


def hash_password(plain: str) -> str:
    """Gera o hash da senha (ex.: Argon2 via pwdlib)."""
    raise NotImplementedError('configurar pwdlib/argon2 — ver CLAUDE.md §8')


def verify_password(plain: str, hashed: str) -> bool:
    """Verifica a senha contra o hash armazenado."""
    raise NotImplementedError('configurar pwdlib/argon2 — ver CLAUDE.md §8')
