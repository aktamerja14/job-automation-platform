# Phase 1: Foundation Setup

Read the root `CLAUDE.md` first. Its rules apply in full; this file narrows them to Phase 1. See `setup.md` in this folder for current status and commands.

## Objective
Establish a clean, working foundation for the frontend and backend without implementing business features.

## Scope

**Backend**
- Python 3.11+, uv, FastAPI, Uvicorn, Pydantic Settings, Pytest, HTTPX2
- Basic application initialization
- `GET /` and `GET /health`
- Automated health endpoint tests

**Frontend**
- Next.js (App Router), React, TypeScript, Tailwind CSS
- Basic application scaffold

**Project**
- Git initialization
- Root `.gitignore`, `.env.example`, `README.md`, `CLAUDE.md`
- Phase documentation

## Endpoint contract

| Request | Status | Body |
|---|---|---|
| `GET /` | 200 | `{"message": "Job Application Automation Platform API"}` |
| `GET /health` | 200 | `{"status": "ok"}` |

`/health` reports only that the process is running. It checks no external service.

## Expected folder structure
Target at the end of Phase 1, not the current state. Generated folders (`.venv`, `node_modules`, `.next`) are omitted.

```
job-automation-platform/
├── .env.example
├── .gitignore
├── CLAUDE.md
├── README.md
├── backend/
│   ├── .python-version
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── main.py
│   └── tests/
│       └── test_health.py
├── docs/phases/phase-1/
│   ├── CLAUDE.md
│   └── setup.md
└── frontend/
    ├── public/
    ├── src/app/
    └── (package, TypeScript, ESLint and Next.js config files)
```

Do not create other folders from the root layout table until a later phase gives them a real file.

## Coding rules
- Python: PEP 8, type hints on all functions.
- TypeScript: strict mode, no `any`.
- `app/main.py` creates the app. With only two trivial routes, no `api/`, `services/` or `schemas/` folders are needed.
- Settings live in `app/config.py` using Pydantic Settings. Nothing else reads the environment.
- Add only settings that Phase 1 code uses.
- Manage backend dependencies with `uv`.
- Declare runtime dependencies in `backend/pyproject.toml`.
- Keep `backend/uv.lock` committed for reproducible installations.
- Put development-only dependencies in the `dev` dependency group.
- Add no packages beyond the project scope without approval.
- Before writing frontend code, read `frontend/AGENTS.md` and the relevant guide in `frontend/node_modules/next/dist/docs/`.

## Testing requirements
- `backend/tests/test_health.py` checks the status code and body of both endpoints.
- Tests run with `uv run python -m pytest` from `backend/` and need no network or `.env` file.
- Frontend: lint and build pass. No frontend test runner in Phase 1.
- Report results only for commands actually run, including failures.

## Security requirements
- No secrets in code or in Git.
- `.env` stays ignored; `.env.example` holds placeholders only.
- No secrets in any `NEXT_PUBLIC_` variable.
- Error responses expose no stack traces or settings values. Leave FastAPI debug mode off.

## Do NOT implement in Phase 1
- Supabase or any database
- Authentication
- LangGraph
- AI providers
- Agents
- Playwright
- Job search
- Resume parsing
- Application automation

## Working rules
- Inspect existing files before modifying them. An existing file may be empty: check, do not assume.
- Never delete existing code without approval.
- Before a destructive operation (deleting files, `git reset --hard`, `git clean`, force push, recreating `.venv` or `node_modules`), explain the command and what it will remove, then wait for approval.
- Commit and push only when asked, on a branch rather than `main`.

## Completion criteria
- [x] Backend starts with Uvicorn.
- [x] `GET /` and `GET /health` match the endpoint contract.
- [x] Backend tests pass.
- [x] Frontend dev server starts.
- [x] Frontend lint and build pass.
- [x] Root `README.md` and `.env.example` exist.
- [x] No secrets or generated folders are tracked by Git.
- [x] `setup.md` matches the real state.
- [x] The user confirms the phase is complete. Only then move the phase marker in the root `CLAUDE.md`.
