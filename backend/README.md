# PrintSmart Backend (Phase 1)

This folder contains the initial FastAPI backend skeleton for PrintSmart.

What is included:

- `app/main.py` — FastAPI entrypoint
- `app/db.py` — SQLAlchemy engine and session setup
- `app/models.py` — basic User model
- `app/api/auth.py` — register/login endpoints (JWT)
- `app/schemas.py` — Pydantic schemas
- `tests/test_auth.py` — basic tests for register/login
- `requirements.txt` — python deps
- `.env.example` — environment variables
- `Dockerfile` — container image

How to run (development):

1. Copy `.env.example` to `.env` and adjust env vars.
2. Install deps (recommended in a venv):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate; pip install -r requirements.txt
```

3. Run the app:

```powershell
uvicorn app.main:app --reload
```

4. Run tests:

```powershell
pytest -q
```

Notes:
- Default `DATABASE_URL` in `.env.example` points to a local SQLite DB for quick development. Switch to PostgreSQL for production and update `DATABASE_URL` accordingly.
- This is the Phase-1 skeleton. Next: implement full auth flows, RBAC, migrations, CI, and the rest of the phases per the project plan.
