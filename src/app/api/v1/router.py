"""Roteador da v1 — registra os módulos de feature."""

from fastapi import APIRouter

from app.modules.users.routes import router as users_router

v1_router = APIRouter()
v1_router.include_router(users_router)
