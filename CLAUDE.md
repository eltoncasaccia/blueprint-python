# 🏛️ Blueprint — Modern Python Enterprise Stack

## 🎯 Objetivo

Blueprint para criação de projetos Python modernos, focados em:

- FastAPI e APIs assíncronas
- SaaS e IA aplicada
- Arquitetura modular por feature
- Observabilidade, escalabilidade e manutenibilidade

> Este é um documento **normativo**. Qualquer agente de IA ou pessoa que crie/mantenha
> código derivado deste blueprint deve seguir as regras abaixo. A **Seção 1 (Política
> de Versões e Compatibilidade)** tem precedência sobre qualquer outra decisão.

---

# 1. 📌 Política de Versões e Compatibilidade (OBRIGATÓRIA)

> **Regra de ouro:** estabilidade e compatibilidade acima de novidade. Na dúvida,
> use a versão **estável** mais amplamente suportada — **nunca** alpha, beta, RC,
> `dev`, `nightly`, `pre-release` ou `latest` não fixado.

## 1.1 Verifique antes de fixar

> **⚠️ Atenção a LLMs — trabalhe sempre com a data atual.** Seu corte de treino é
> anterior a hoje. **Nunca** conclua que uma lib, versão, API ou ferramenta "não
> existe", "é beta" ou "é a mais recente" com base na sua memória — esse
> conhecimento está desatualizado por construção. Trate a **data corrente do sistema
> como autoritativa** e **verifique tudo na fonte** (PyPI, repositório, docs oficiais
> via context7) antes de afirmar ou fixar. Na dúvida entre "não conheço" e "não
> existe", a resposta correta é **verificar**, não assumir.

As versões abaixo (Seção 2) são um **baseline conhecido-bom**, não a verdade eterna.
Antes de adicionar ou atualizar **qualquer** dependência:

1. Confirme a **última versão estável** na fonte oficial (PyPI / repositório do projeto).
2. Confirme a **compatibilidade com a versão de Python** alvo (Seção 1.3).
3. Confirme a compatibilidade **entre as dependências** (deixe o resolvedor do `uv`
   resolver; se houver conflito, ajuste — **nunca** force com `--no-deps`).
4. Prefira releases com maturidade em produção, não a que saiu há poucas horas.

> Em caso de dúvida sobre a versão ou a API atual de uma lib, **consulte a
> documentação oficial** (ex.: via context7) em vez de assumir de memória.

## 1.2 Como fixar versões (pinning)

- **Aplicações/serviços (caso deste blueprint):** o `pyproject.toml` declara faixas
  de compatibilidade; o **lockfile `uv.lock` garante builds reproduzíveis** e deve
  ser **versionado**. Toda instalação usa `uv sync` (respeita o lock).
- **Bibliotecas publicáveis:** use limites, não pinos exatos.
  Ex.: `sqlalchemy>=2.0,<2.1`. Permita patches/minors compatíveis.
- **Nunca** use `*`, `latest`, ou faixas abertas (`>=X` sem teto) em produção sem
  o lockfile congelando a resolução.
- Não atualize dependências de forma oportunista junto a uma feature: trate upgrades
  como mudança **isolada e revisada** (leia o CHANGELOG, rode os testes).

## 1.3 Versão de Python

- **Baseline mínimo:** Python **3.12**. Não use sintaxe/APIs que quebrem em 3.12 sem
  elevar o piso explicitamente.
- **Recomendado:** **3.13** (estável e com amplo suporte do ecossistema).
- **Nunca** use versões em End-of-Life. Verifique o status em
  <https://devguide.python.org/versions/>.
- Declare o piso em `pyproject.toml` e fixe a versão exata usada em `.python-version`:

  ```toml
  requires-python = ">=3.13"
  ```

- **Aplicações** (caso deste blueprint): use apenas o **piso** (`>=3.13`), sem teto.
  O ambiente é controlado pelo `.python-version` + `uv.lock`, então capar a versão
  só limita upgrades sem ganho. **Não** ponha teto em `requires-python` de app.
- **Bibliotecas publicáveis:** também evite teto em `requires-python` — ele restringe
  quem consome a lib. Restrinja por dependência, não pela versão de Python.

## 1.4 Critérios de escolha de bibliotecas

Ao escolher uma lib/framework, priorize nesta ordem:

1. **Estável e mantida ativamente** (releases/commits recentes).
2. **Compatível** com a faixa de Python e com as demais dependências.
3. **Amplamente adotada** e bem documentada.
4. **Tipada** (expõe `py.typed`).
5. Licença permissiva e compatível com o uso do projeto.

Não introduza dependência para resolver o que a biblioteca padrão já resolve bem.

---

# 2. 🛠️ Stack Oficial

Versões abaixo são o **baseline conhecido-bom** (verificado em jun/2026). Confirme a
última estável e a compatibilidade conforme a Seção 1.1 antes de fixar. As faixas
fixam um **piso** e travam na próxima major; o `uv.lock` congela a resolução exata.

## Base

| Ferramenta | Faixa sugerida   | Função                          |
|------------|------------------|---------------------------------|
| Python     | `>=3.13`         | Runtime (sem teto — ver 1.3)    |
| uv         | última estável   | Gerenciador de pacotes/ambiente |
| Ruff       | `>=0.15,<1.0`    | Lint + format                   |
| mypy       | `>=1.13,<2.0`    | Type checking (obrigatório)     |
| pytest     | `>=9,<10`        | Testes                          |
| taskipy    | `>=1.14,<2.0`    | Task runner (atalhos do projeto)|

## Backend

| Lib                | Faixa sugerida  | Observação                       |
|--------------------|-----------------|----------------------------------|
| FastAPI            | `>=0.115,<1.0`  | API async                        |
| Pydantic           | `>=2.9,<3.0`    | v2 obrigatório (não usar v1)     |
| pydantic-settings  | `>=2.5,<3.0`    | Config via env                   |
| SQLAlchemy         | `>=2.0,<2.1`    | API 2.0 async (não usar 1.x)     |
| asyncpg            | `>=0.30,<1.0`   | Driver PostgreSQL async          |
| Alembic            | `>=1.13,<2.0`   | Migrations                       |
| redis              | `>=5,<6`        | Cliente async (`redis.asyncio`)  |
| httpx2             | `>=2.4,<3.0`    | HTTP client async (sucessor do httpx, mantido pela Pydantic) |

## Dados / IA

| Lib       | Faixa sugerida | Uso                         |
|-----------|----------------|-----------------------------|
| Polars    | `>=1,<2`       | ETL / analytics             |
| DuckDB    | `>=1,<2`       | Consultas analíticas locais |
| openai    | `>=1.50,<2.0`  | SDK OpenAI                  |
| pydantic-ai | última estável | Agentes tipados           |
| langgraph | última estável | Orquestração de agentes     |

## Observabilidade

- **Logfire** — última estável (spans/tracing da aplicação)
- **Langfuse** — última estável (tracing de LLM: custo, latência, qualidade)

## Infraestrutura

- Docker + Docker Compose (Compose Spec atual, sem chave `version:` legada)
- GitHub Actions (use `actions/checkout@v4`+ e `astral-sh/setup-uv@v5`+)

## Configuração de lint/format (Ruff)

Padrão do blueprint (ver `pyproject.toml` canônico):

- **`preview = false`** em lint **e** format. `preview` liga regras/formatação
  instáveis que mudam entre releases — incompatível com a meta de reprodutibilidade.
  Ligue por projeto, conscientemente, só se precisar de uma regra específica.
- **Regras selecionadas:** `F, E, W, I, PL, PT, ASYNC, B, UP, RUF`.
  `ASYNC` é essencial num blueprint async-first; `B` (bugbear), `UP` (pyupgrade) e
  `RUF` agregam segurança e modernização a baixo custo.
- **Estilo:** `line-length = 79`, `quote-style = "single"`.
- **`extend-exclude = ["migrations"]`** — não lintar código gerado pelo Alembic.

> Ruff faz lint + format, **não** type-checking. A tipagem é garantida pelo **mypy**
> (etapa separada e obrigatória no CI e no `task test`/pipeline local).

---

# 3. 🧠 Princípios Arquiteturais

Prioridades, em ordem de precedência quando houver tensão entre elas:

1. **Simplicidade** antes de abstrações excessivas
2. **Async por padrão** (todo I/O assíncrono)
3. **Tipagem forte** (type hints obrigatórios em APIs públicas)
4. **Testabilidade** e deploy reproduzível
5. **Observabilidade** integrada
6. **Modularidade** por feature (ownership claro)
7. **Manutenibilidade** e clareza

---

# 4. 📁 Estrutura de Diretórios (layout `src/`)

```text
/
├── .python-version          # fixa a versão de Python (Seção 1.3)
├── .env.example             # versionado; .env NÃO é versionado
├── pyproject.toml           # metadados, deps e config de ferramentas
├── uv.lock                  # lockfile — versionar (Seção 1.2)
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── README.md
│
├── migrations/
│
├── src/
│   └── app/
│       ├── main.py
│       │
│       ├── core/
│       │   ├── config.py
│       │   ├── database.py
│       │   ├── security.py
│       │   ├── logging.py
│       │   └── dependencies.py
│       │
│       ├── shared/
│       │   ├── exceptions/
│       │   ├── responses/
│       │   ├── pagination/
│       │   ├── utils/
│       │   └── schemas/
│       │
│       ├── api/
│       │   ├── router.py
│       │   └── v1/
│       │
│       └── modules/
│           └── users/
│               ├── models.py
│               ├── schemas.py
│               ├── repository.py
│               ├── service.py
│               ├── routes.py
│               └── exceptions.py
│
└── tests/
    ├── unit/
    ├── integration/
    └── e2e/
```

- Use o layout **`src/`**: evita imports acidentais do diretório de trabalho.
- Toda configuração de ferramenta (Ruff, mypy, pytest) vive no **`pyproject.toml`**
  (fonte única de configuração).

---

# 5. 🧩 Arquitetura por Feature

Cada módulo representa um domínio isolado:

```text
modules/
  users/
  auth/
  billing/
  notifications/
```

Evite estruturas globais por tipo técnico (`routers/`, `services/`, `models/`).
A modularização prioriza: **isolamento, manutenção, escalabilidade e ownership.**

## Camadas e responsabilidades

| Camada       | Responsabilidade                         | Regras                                                        |
|--------------|------------------------------------------|---------------------------------------------------------------|
| **Routes**   | Adaptar HTTP ↔ Service (rotas finas)     | Sem regra de negócio; sem SQL                                 |
| **Schemas**  | DTOs de entrada/saída (Pydantic v2)      | Validação de dados                                            |
| **Service**  | Regras de negócio                        | Não conhece FastAPI, Request/Response, nem executa SQL direto |
| **Repository**| Queries e persistência                  | Recebe `AsyncSession`; concentra todo o SQL                   |
| **Models**   | Entidades ORM (SQLAlchemy 2.0)           | Apenas mapeamento                                             |

### Model (SQLAlchemy 2.0)

```python
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
```

### Schema (Pydantic v2)

```python
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
```

### Service

```python
class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    async def register_user(self, data: UserCreate) -> User:
        existing = await self.repository.get_by_email(data.email)
        if existing:
            raise UserAlreadyExistsError()
        return await self.repository.create(data)
```

### Repository

```python
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_email(self, email: str) -> User | None:
        query = select(User).where(User.email == email)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
```

---

# 6. 🗄️ Banco de Dados

- **PostgreSQL** como banco principal
- **SQLAlchemy 2.0 async** + **asyncpg** como driver
- **Alembic obrigatório** para migrations
- **Nunca** usar `Base.metadata.create_all()` em produção — toda mudança de schema
  passa por migration versionada

---

# 7. ⚡ Async First

Todo I/O deve ser assíncrono: rotas, banco, APIs externas, Redis e filas.
Não bloqueie o event loop com chamadas síncronas pesadas (use `run_in_executor`
ou libs async equivalentes quando necessário).

---

# 8. 🔐 Segurança

- Autenticação **JWT** + **OAuth2**
- **Password hashing** (ex.: `pwdlib`/`argon2` — não use algoritmos depreciados)
- **Segredos fora do código**: sempre via variáveis de ambiente (`pydantic-settings`)
- `.env` **nunca** versionado; manter `.env.example` atualizado
- **Rate limiting** e **CORS** configurados explicitamente
- Mantenha dependências sem CVEs conhecidas (audite no CI)

---

# 9. 📊 Observabilidade

## Logfire — instrumentação da aplicação

```python
with logfire.span("create-user"):
    ...
```

## Langfuse — tracing de LLM

Usar para: tracing, custo, latência e qualidade das chamadas de modelo.

---

# 10. 🧪 Testes

**Stack:** pytest + pytest-asyncio + pytest-cov.

| Tipo         | Escopo                              |
|--------------|-------------------------------------|
| **Unit**     | services, utils, regras             |
| **Integration** | banco, repositories, Redis       |
| **E2E**      | rotas, autenticação, fluxo completo |

- Testes determinísticos e independentes de ordem.
- Use fixtures do pytest; evite estado global compartilhado.
- Cubra caminho feliz **e** casos de borda/erro.
- Mantenha (ou aumente) a cobertura ao alterar código.

---

# 11. 🐳 Docker & CI/CD

## Docker

Todo projeto possui `Dockerfile` e `docker-compose.yml` com, no mínimo, os serviços:
**api**, **postgres**, **redis**. Use imagens base com **tag de versão fixa**
(ex.: `python:3.13-slim`), nunca `latest`.

## GitHub Actions — pipeline mínima

Executar, nesta ordem, e falhar se qualquer etapa falhar:

```text
ruff format --check  →  ruff check  →  mypy  →  pytest  →  build Docker
```

---

# 12. 📈 Dados e IA

- **Polars** — CSVs grandes, analytics, ETL, agregações
- **DuckDB** — consultas analíticas, parquet, datasets locais

## Ordem recomendada para IA / Agentes

1. OpenAI SDK (chamada direta)
2. Structured outputs
3. Tool calling
4. PydanticAI (agentes tipados)
5. LangGraph (orquestração de fluxos complexos)

Adote o nível mais simples que resolver; só suba de camada quando houver necessidade real.

---

# 13. ⚙️ Comandos

> Não fixe versões "na mão" sem necessidade: deixe o `uv` resolver e **comite o
> `uv.lock`**. Reproduza ambientes com `uv sync` (respeita o lock).

## Criar projeto

```bash
uv init --package
```

## Dependências principais

```bash
uv add fastapi[standard] pydantic pydantic-settings sqlalchemy asyncpg alembic \
       redis httpx2 logfire langfuse polars duckdb
```

## Dependências de desenvolvimento (PEP 735 — grupo `dev`)

```bash
uv add --dev pytest pytest-asyncio pytest-cov ruff mypy taskipy pre-commit
```

## Verificação local (rodar antes de concluir qualquer tarefa)

Os atalhos abaixo são definidos via **taskipy** no `pyproject.toml`. Os hooks
`pre_*`/`post_*` encadeiam as etapas automaticamente (ex.: `task test` roda lint
antes e gera o relatório de cobertura depois).

```bash
task format   # ruff format (pre: ruff check --fix)
task lint     # ruff check (pre: task format)
task typecheck# mypy src
task test     # pytest --cov (pre: task lint; post: coverage html)
task run      # fastapi dev
```

Equivalentes sem taskipy: `uv run ruff format .`, `uv run ruff check . --fix`,
`uv run mypy src`, `uv run pytest`.

## Sincronização e caches

- Após alterar dependências no `pyproject.toml`, **re-resolva**: `uv sync`
  (ou `uv lock` para só atualizar o `uv.lock`). Comite o `uv.lock`.
- Os caches de ferramentas (`.ruff_cache`, `.mypy_cache`, `.pytest_cache`,
  `__pycache__`) são **auto-invalidados** por conteúdo + versão da ferramenta — não
  os limpe por rotina. Limpe apenas como **troubleshooting deliberado**, quando
  houver suspeita real de estado inconsistente (ex.: troca de versão de Python):

  ```bash
  find . -type d -name '__pycache__' -prune -exec rm -rf {} +
  rm -rf .mypy_cache .pytest_cache .ruff_cache
  uv run mypy --no-incremental src     # ignora o cache do mypy numa rodada
  ```

## Ciclo de vida da aplicação (start / status / stop)

> **Antes de iniciar, verifique se já não está rodando.** Não suba uma segunda
> instância na mesma porta nem empilhe containers duplicados.

**1. Pre-flight (checar antes de subir):**

```bash
task ps                      # status dos serviços do Compose
docker compose ps            # idem (sem taskipy)
lsof -i :8000                # algo já ocupa a porta da API? (macOS/Linux)
```

Se a porta estiver ocupada pela própria stack, **reutilize** o que está no ar; se
for processo órfão de execução anterior, derrube-o (passo 3) antes de subir.

**2. Subir / acompanhar:**

```bash
task up        # docker compose up -d   (stack em background)
task logs      # docker compose logs -f
task run       # dev server local (foreground, hot reload)
```

**3. Encerrar — sempre de forma graciosa e direcionada:**

```bash
task down      # docker compose down    (encerra a stack que VOCÊ subiu)
# dev server em foreground: Ctrl+C
# se um processo ficou órfão, mate pelo ALVO (porta), não em massa:
kill "$(lsof -t -i :8000)"   # encerra só quem está na porta 8000
```

> **Nunca** faça teardown indiscriminado (`pkill -9 python`, `killall`, matar por
> nome genérico): isso derruba processos não relacionados. Encerre **apenas** o que
> você iniciou — pela stack do Compose ou pelo PID/porta específico. Prefira sinal
> gracioso (`SIGTERM`/`down`) a `-9`, reservado a travamentos reais.

## Migrations e reset do banco

```bash
task migrate         # alembic upgrade head (aplica migrations pendentes)
task reset --yes     # DESTRUTIVO: recria o schema e reaplica as migrations
```

`task reset` (script `scripts/reset_db.py`) é **destrutivo** e tem **proteção em
duas camadas**, ambas obrigatórias:

1. **Allow-list de ambiente (default-deny):** só executa se `ENVIRONMENT` ∈
   `{development, local, test}`. Em `production`/`staging`/qualquer outro valor, ele
   **recusa e sai com erro** — sem tocar no banco.
2. **Confirmação explícita:** exige `--yes` (ou `CONFIRM_RESET=1`). Sem isso, recusa.

O hook `post_reset` só roda `task migrate` **se o reset for confirmado e bem
sucedido** (exit 0) — se a guarda barrar, nada é reaplicado. Toda operação
destrutiva nova deve seguir este mesmo padrão (guarda de ambiente + confirmação).

---

# 14. 🔀 Git e Versionamento

## Modelo de branches

- **`main`** (ou `prod`/`master`) — produção. Sempre estável e deployável.
  **Protegida:** nunca commite direto nela; nunca `push --force`.
- **`dev`** — integração do trabalho em andamento. É a branch de trabalho padrão.
- Fluxo: trabalhe em `dev` → integre em `main` via **Pull Request** revisado.
  (Mapeia 1:1 com os ambientes: `dev` → `ENVIRONMENT=development`, `main` → `production`.)
- Para mudanças maiores, use branches curtas a partir de `dev`
  (`feat/...`, `fix/...`) e abra PR de volta para `dev`.

## Antes de commitar — revise, não confie

1. **`git status`** — veja o que mudou e o que está/não está rastreado.
2. **`git diff`** (e `git diff --staged`) — **leia** as alterações antes de aceitá-las.
   Confirme que não há segredos, `.env`, artefatos gerados ou lixo de debug.
3. **Stage seletivo** — `git add <caminho>` ou `git add -p`. **Não** use `git add -A`
   às cegas; ele captura tudo, inclusive o que não devia subir (mantenha o
   `.gitignore` em dia — regra de §15).
4. **Commits atômicos** — uma mudança lógica por commit. Se o diff mistura assuntos
   não relacionados, **separe** em vários commits.
5. Rode **lint + tipos + testes** antes de commitar (§13).

## Conventional Commits (dirige o versionamento)

Formato: `tipo(escopo opcional): descrição` — imperativo, minúsculo, sem ponto final.

```text
feat(users): adiciona endpoint de criação de usuário
fix(auth): corrige expiração de token
docs(readme): documenta o fluxo de migrations
```

| Tipo                | Uso                                   | Efeito no SemVer |
|---------------------|---------------------------------------|------------------|
| `feat`              | nova funcionalidade                   | **minor** (0.x.0)|
| `fix`               | correção de bug                       | **patch** (0.0.x)|
| `docs` `style` `refactor` `test` `chore` `build` `ci` `perf` | mudanças sem alterar a API pública | sem bump (ou patch) |
| `feat!` / `fix!` ou rodapé `BREAKING CHANGE:` | mudança incompatível | **major** (x.0.0) |

- A consistência dos tipos é o que permite **gerar CHANGELOG e calcular a próxima
  versão automaticamente** — por isso eles importam, não são enfeite.
- Mantenha o assunto ≤ ~72 caracteres; detalhes no corpo do commit, se necessário.

## pull / push

- **Atualize antes de divergir:** `git pull --rebase` na sua branch para manter
  histórico linear e evitar merges de ruído.
- **Push** só para a branch correta (`dev`, ou a branch da PR) — **nunca**
  force-push em `main`/`dev` compartilhadas.
- **Commit/push só quando solicitado** (§15). Se estiver na branch default (`main`),
  **crie/troque para `dev`** antes de commitar.

---

# 15. 🧭 Regras Obrigatórias para a IA

1. **Seção 1 (versões/compatibilidade) tem precedência** — prefira sempre versões
   estáveis e compatíveis; **trabalhe com a data atual** e **verifique na fonte**
   antes de fixar. Nunca afirme que algo "não existe" só porque não está na sua
   memória (§1.1).
2. Async por padrão.
3. SQL apenas no Repository.
4. Service concentra regras de negócio (sem conhecer FastAPI).
5. Rotas finas.
6. Tipagem obrigatória em APIs públicas (use `X | None`, `list[int]`, etc.).
7. Pydantic v2 para validação.
8. Alembic para migrations (nunca `create_all()` em produção).
9. Observabilidade integrada (Logfire/Langfuse).
10. Arquitetura modular por feature; evite abstrações prematuras.
11. Segredos sempre fora do código.
12. **`.gitignore` em dia** — ao criar/gerar qualquer arquivo que não deva ser
    versionado (segredos, `.env`, artefatos gerados, dumps, bancos locais, caches,
    relatórios de cobertura), adicione-o ao `.gitignore` antes de finalizar.
13. **Re-locke após mexer em dependências** — alterou o `pyproject.toml`? Rode
    `uv lock` / `uv sync` para o `uv.lock` não ficar defasado. **Não** limpe caches
    de ferramentas por rotina (são auto-invalidados); só remova um cache específico
    como troubleshooting deliberado (ver §13).
14. **Ciclo de vida da app** — antes de iniciar, verifique se já não está rodando
    (porta/serviço); ao encerrar, faça teardown **gracioso e direcionado** (só o que
    você subiu). Nunca `pkill`/`killall` em massa (ver §13).
15. **Operações destrutivas (reset/drop/truncate/`down -v`) exigem guarda** de
    ambiente (allow-list de dev, default-deny) **e** confirmação explícita. **Nunca**
    rode-as contra produção/staging (ver §13).
16. Rode lint + tipos + testes antes de considerar a tarefa concluída.
17. **Git** — revise o diff antes de commitar, faça stage seletivo, commits
    atômicos em **Conventional Commits**; trabalhe em `dev`, nunca direto em
    `main`/`prod` (ver §14).
18. Não faça commit/push a menos que solicitado.

---

# 16. 🚫 Antipadrões a Evitar

- Fixar versões pré-lançamento (alpha/beta/rc/dev/nightly) ou `latest` em produção.
- Faixas de versão abertas sem lockfile.
- Misturar gerenciadores de pacote/ambiente no mesmo projeto.
- Dependências não usadas ou redundantes (duas libs para a mesma função).
- Pydantic v1 ou SQLAlchemy 1.x em código novo.
- `create_all()` em produção.
- Abstrações prematuras: Clean Architecture exagerada, GenericRepository
  desnecessário, microservices cedo demais, overengineering.
- Código sem type hints em APIs públicas.
- Suprimir avisos com `# noqa` / `# type: ignore` sem justificativa.
- `git add -A` às cegas, commits "gigantes" misturando assuntos, `push --force`
  em branch compartilhada, ou commitar direto em `main`/`prod`.

---

# ✅ Resultado Esperado

Projeto final: **modular, async, tipado, observável, testável, reproduzível e pronto
para produção** — reutilizável como boilerplate profissional, sempre sobre versões
**estáveis e mutuamente compatíveis**.
