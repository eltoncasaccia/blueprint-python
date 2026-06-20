"""Reset do banco de DESENVOLVIMENTO (operação destrutiva).

Apaga e recria o schema `public`. As migrations devem ser reaplicadas depois
(o task `reset` faz isso automaticamente via hook `post_reset`).

Proteção em duas camadas (CLAUDE.md §13):
  1. Allow-list de ambiente: roda apenas em dev/local/test (default-deny).
  2. Confirmação explícita: exige `--yes` (ou `CONFIRM_RESET=1`).

Uso:
    task reset --yes
    # ou, direto:
    uv run python scripts/reset_db.py --yes
"""

from __future__ import annotations

import argparse
import asyncio
import os
import sys

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine

from app.core.config import settings

# Default-deny: qualquer ambiente fora desta lista é recusado.
ALLOWED_ENVIRONMENTS = {'development', 'local', 'test'}


async def _recreate_schema() -> None:
    engine = create_async_engine(settings.database_url)
    async with engine.begin() as conn:
        await conn.execute(text('DROP SCHEMA IF EXISTS public CASCADE'))
        await conn.execute(text('CREATE SCHEMA public'))
    await engine.dispose()


def main() -> int:
    parser = argparse.ArgumentParser(description='Reset do banco de dev.')
    parser.add_argument(
        '--yes', action='store_true', help='confirma a operação destrutiva'
    )
    args = parser.parse_args()

    env = settings.environment.lower()
    if env not in ALLOWED_ENVIRONMENTS:
        print(
            f'RECUSADO: reset bloqueado em '
            f'ENVIRONMENT={settings.environment!r}. '
            f'Permitido apenas em {sorted(ALLOWED_ENVIRONMENTS)}.',
            file=sys.stderr,
        )
        return 1

    confirmed = args.yes or os.environ.get('CONFIRM_RESET') == '1'
    if not confirmed:
        print(
            'RECUSADO: operação destrutiva sem confirmação. '
            'Reexecute com --yes (ou CONFIRM_RESET=1).',
            file=sys.stderr,
        )
        return 1

    print(f'Recriando o schema public (ENVIRONMENT={env})...')
    asyncio.run(_recreate_schema())
    print('Schema recriado. Reaplicando migrations...')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
