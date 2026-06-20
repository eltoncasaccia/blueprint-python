<!--
  README template do blueprint. Preencha os campos <entre-colchetes> e remova as
  seções que não se aplicarem. Não duplique regras de padrão aqui — elas vivem no
  CLAUDE.md; este arquivo é para HUMANOS rodarem o projeto.
-->

# <Nome do Projeto>

<Descrição em uma linha do que o serviço faz.>

---

## Requisitos

- **Python** `>=3.13` (fixado em `.python-version`)
- **[uv](https://docs.astral.sh/uv/)** (gerenciador de pacotes/ambiente)
- **Docker** + **Docker Compose** (para Postgres/Redis locais)

> Política de versões e padrões de código: ver **[CLAUDE.md](./CLAUDE.md)**.

## Setup

```bash
# 1. Instalar dependências (cria o .venv e respeita o uv.lock)
uv sync

# 2. Configurar variáveis de ambiente
cp .env.example .env
# edite o .env com suas credenciais

# 3. Subir serviços de apoio (Postgres, Redis)
docker compose up -d postgres redis

# 4. Aplicar as migrations
uv run alembic upgrade head
```

## Como rodar

```bash
task run                 # desenvolvimento (hot reload) em http://localhost:8000
task run_host            # exposto em 0.0.0.0 (acesso na rede local)
```

Ou tudo via containers:

```bash
docker compose up --build
```

Documentação interativa da API: `http://localhost:8000/docs`

## Configuração

Variáveis lidas do ambiente (ver `.env.example` para a lista completa):

| Variável        | Descrição                          | Exemplo                                   |
|-----------------|------------------------------------|-------------------------------------------|
| `DATABASE_URL`  | DSN async do PostgreSQL            | `postgresql+asyncpg://user:pass@localhost/db` |
| `REDIS_URL`     | URL do Redis                       | `redis://localhost:6379/0`                |
| `SECRET_KEY`    | Chave para assinatura de JWT       | `<gerar com: openssl rand -hex 32>`       |

> Segredos **nunca** vão para o repositório. O `.env` é ignorado pelo git.

## Banco de dados & Migrations

```bash
uv run alembic revision --autogenerate -m "<descrição>"   # criar migration
uv run alembic upgrade head                               # aplicar
uv run alembic downgrade -1                               # reverter a última
```

## Testes

```bash
task test                # lint + typecheck + pytest + cobertura (htmlcov/)
uv run pytest tests/unit # subconjunto específico
```

## Qualidade de código

```bash
task format     # ruff format (+ ruff check --fix)
task lint       # ruff check
task typecheck  # mypy
task check      # lint + typecheck
```

## Estrutura do projeto

```text
src/app/
  core/        # config, database, security, logging, dependencies
  shared/      # exceptions, responses, pagination, utils, schemas
  api/         # router + versões (v1/...)
  modules/     # features isoladas: models, schemas, repository, service, routes
tests/         # unit / integration / e2e
```

Detalhes de arquitetura (camadas, regras por feature): **[CLAUDE.md](./CLAUDE.md)**.

## Licença

<Licença — ex.: MIT>
