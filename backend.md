# FOS Backend — Architecture Reference

## 1. Environment & Tooling

- **Stack:** Python, FastAPI, PostgreSQL, SQLAlchemy 2.0, Alembic, Pydantic v2
- **Package & Env Manager:** `uv` (isolated `.venv` inside `FOS/backend`)
- **Execution Rule:** Run all CLI commands from `FOS/backend/` using `uv run` (e.g., `uv run fastapi dev`, `uv run alembic upgrade head`, `uv run pytest`).

---

## 2. Folder Structure (Domain Pockets)

```text
FOS/backend/
├── ARCHITECTURE.md
├── pyproject.toml
├── uv.lock
├── .env                    # Secrets & DATABASE_URL (gitignored)
├── .env.example            # Safe env variable template
├── alembic.ini
├── alembic/
│   └── env.py
├── app/
│   ├── __init__.py
│   ├── main.py             # FastAPI app instance & router registration
│   ├── core/               # Global infrastructure only
│   │   ├── __init__.py
│   │   ├── config.py       # Pydantic BaseSettings reading .env
│   │   ├── database.py     # Engine, SessionLocal, Base, get_db()
│   │   └── exceptions.py   # Shared domain/HTTP exceptions
│   ├── auth/               # Authentication & JWT guards (no DB models)
│   │   ├── __init__.py
│   │   ├── schemas.py
│   │   ├── service.py
│   │   ├── router.py
│   │   └── dependencies.py # get_current_user
│   ├── users/              # User accounts & profiles
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── repository.py
│   │   ├── service.py
│   │   └── router.py
│   ├── leads/              # Pre-deal pipeline (models, schemas, repository, service, router)
│   ├── clients/            # Converted clients (models, schemas, repository, service, router)
│   ├── projects/           # Client engagements (models, schemas, repository, service, router)
│   └── invoices/           # Billing & payments (models, schemas, repository, service, router)
└── tests/
    ├── conftest.py
    └── ...
```
