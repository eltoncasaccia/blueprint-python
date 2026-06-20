"""Configuração de logging da aplicação.

Para observabilidade completa, integre o Logfire (CLAUDE.md §9):
    uv add logfire
e configure-o aqui, mantendo o `logging` padrão como fallback.
"""

import logging


def configure_logging(level: int = logging.INFO) -> None:
    """Configura o logging raiz. Chamada no lifespan da aplicação."""
    logging.basicConfig(
        level=level,
        format='%(asctime)s %(levelname)s %(name)s %(message)s',
    )
