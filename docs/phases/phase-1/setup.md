# Phase 1 Setup Guide

## Overview
Phase 1 builds a runnable, testable skeleton for the frontend and backend, with no business features. Rules and completion criteria are in `CLAUDE.md` in this folder.

**Status: in progress.** The backend is implemented and verified; the frontend checks, root `README.md` and `.env.example` are still pending.

> Verified: backend tests, a Uvicorn start (without `--reload`) with requests to `/` and `/health`, and that `.venv` matches `requirements.txt`. The install, virtual environment, Swagger and frontend instructions were not run.

## Technology stack

| Area | Technology | Version found |
|---|---|---|
| Backend language | Python | 3.11.9 (`backend/.venv`) |
| Web framework | FastAPI | 0.165.2 |
| Server | Uvicorn | 0.55.0 |
| Settings | Pydantic Settings | 2.16.4 |
| Tests | Pytest | 9.2.0 |
| HTTP client | HTTPX | 0.29.0 |
| Frontend framework | Next.js (App Router) | 16.5.0 |
| UI | React | 19.3.1 |
| Language | TypeScript | ^5 |
| Styling | Tailwind CSS | 4.3.3 |
| Linting | ESLint | ^10 |

Backend versions are the pins in `requirements.txt`; frontend versions are from `package.json`.

## Current folder structure
Generated folders (`.git`, `.venv`, `node_modules`, caches) are omitted.

```
job-automation-platform/
├── .gitignore
├── CLAUDE.md
├── backend/
│   ├── requirements.txt
│   ├── app/
│   │   ├── __init__.py        (empty)
│   │   ├── config.py
│   │   └── main.py
│   └── tests/
│       └── test_health.py
├── docs/phases/phase-1/
│   ├── CLAUDE.md
│   └── setup.md
└── frontend/
    ├── AGENTS.md
    ├── README.md
    ├── eslint.config.mjs
    ├── next-env.d.ts
    ├── next.config.ts
    ├── package-lock.json
    ├── package.json
    ├── tsconfig.json
    ├── public/                (file, globe, next, vercel, window .svg)
    └── src/app/
        ├── favicon.ico
        ├── globals.css
        ├── layout.tsx
        └── page.tsx
```

## Purpose of each file and folder

| Path | Purpose |
|---|---|
| `.gitignore` | Excludes Python caches, virtualenvs, `.env` files (not `.env.example`), Node and build output, logs, IDE and OS files |
| `CLAUDE.md` | Project-wide rules, architecture and roadmap |
| `docs/phases/phase-1/` | Phase 1 rules and this guide |
| `backend/` | Python API |
| `backend/requirements.txt` | Pinned backend dependencies |
| `backend/.venv/` | Local virtual environment (ignored by Git) |
| `backend/app/` | Application package |
| `backend/app/__init__.py` | Marks `app` as a package; empty, which is fine |
| `backend/app/main.py` | Creates the FastAPI app with `GET /` and `GET /health` |
| `backend/app/config.py` | Settings (Pydantic Settings): `app_name`, overridable with the `APP_NAME` environment variable |
| `backend/tests/` | Backend tests |
| `backend/tests/test_health.py` | Tests status and body of `/` and `/health` |
| `frontend/` | Next.js app |
| `frontend/AGENTS.md` | Next.js guidance for coding agents; `next dev` rewrites its marked blocks |
| `frontend/README.md` | Default `create-next-app` readme |
| `frontend/package.json` | Scripts and dependencies |
| `frontend/package-lock.json` | Locked dependency tree |
| `frontend/next.config.ts` | Enables `cacheComponents` and `partialPrefetching`; runs Tailwind through a Turbopack loader |
| `frontend/tsconfig.json` | TypeScript settings: strict mode, `@/*` maps to `src/*` |
| `frontend/eslint.config.mjs` | ESLint configuration |
| `frontend/next-env.d.ts` | Next.js type declarations (generated; do not edit) |
| `frontend/public/` | Static files from the starter template |
| `frontend/src/app/layout.tsx` | Root layout; title is still "Create Next App" |
| `frontend/src/app/page.tsx` | Default starter home page |
| `frontend/src/app/globals.css` | Tailwind import and theme variables |
| `frontend/src/app/favicon.ico` | Browser tab icon |

## Setup
All commands are for Windows PowerShell. Start from the project root, keeping the quotes:

```powershell
Set-Location "F:\AI & ML\Gen AI\job-automation-platform"
```

### Python virtual environment
`backend\.venv` already exists. Create it only on a fresh clone:

```powershell
Set-Location backend
python -m venv .venv
```

Activate it (from `backend\`):

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks the script, allow it for the current window only, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Run `deactivate` to leave the environment. Activation is optional: you can call `.\.venv\Scripts\python` directly, as the commands below do.

### Install backend dependencies
From `backend\`:

```powershell
.\.venv\Scripts\python -m pip install -r requirements.txt
```

### Run backend tests
From `backend\`:

```powershell
.\.venv\Scripts\python -m pytest
```

Expected: 2 passed, with one `StarletteDeprecationWarning` saying `TestClient` should use `httpx2` instead of `httpx`. Use `python -m pytest` as shown, so that `backend\` is on the import path.

### Start the FastAPI server
From `backend\`:

```powershell
.\.venv\Scripts\python -m uvicorn app.main:app --reload
```

The server listens on http://127.0.0.1:8000:

| Request | Response |
|---|---|
| `GET /` | 200 `{"message":"Job Application Automation Platform API"}` |
| `GET /health` | 200 `{"status":"ok"}` |

### Swagger documentation
Once the server runs:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI schema: http://127.0.0.1:8000/openapi.json

### Frontend
From `frontend\`:

```powershell
npm install        # only on a fresh clone or after dependency changes
npm run dev        # development server, http://localhost:3000 by default
npm run lint
npm run build
```

## Git

The repository is already initialized, with an `origin` remote.

```powershell
git status
git switch feat/phase-1-backend      # existing branch; work here, not on main
git diff
git add <files>
git commit -m "feat: add health endpoint"
git push -u origin feat/phase-1-backend
```

### Commit conventions
- Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`.
- One logical change per commit, with a short imperative subject.
- Never commit secrets, `.venv`, `node_modules` or build output.
- Commit and push only when asked.

## Troubleshooting: `&` in the project path
The path contains `AI & ML`. `&` is a special character in both PowerShell and `cmd.exe`.

**A command fails when you type the path.** Quote the whole path. To run an executable by its quoted full path, put `&` (the PowerShell call operator) in front:

```powershell
& "F:\AI & ML\Gen AI\job-automation-platform\backend\.venv\Scripts\python.exe" --version
```

**An npm script fails with "is not recognized" or "Cannot find module" and a path cut off at `F:\AI`.** npm runs scripts through `cmd.exe`, and the command shims in `node_modules\.bin` can break on `&`. The `dev` script already avoids this by calling Next.js through `node`. `build`, `start` and `lint` still use the shims, so they may fail. This has not been tested. To bypass the shims, run from `frontend\`:

```powershell
node .\node_modules\next\dist\bin\next build
node .\node_modules\next\dist\bin\next start
node .\node_modules\eslint\bin\eslint.js
```

The same applies to other tools run with `npx`. Moving the project to a path without `&` also solves it; recreate `backend\.venv` after moving, because a virtual environment stores absolute paths.

## Implementation status

### Completed
- Git repository with an initial commit (`chore: initialize project structure`)
- Root `.gitignore` and `CLAUDE.md`
- Backend virtual environment with the main Phase 1 packages installed
- Pinned `backend/requirements.txt`
- Settings in `backend/app/config.py`
- FastAPI app with `GET /` and `GET /health` in `backend/app/main.py`
- Tests in `backend/tests/test_health.py`, passing
- Uvicorn start and both endpoints checked
- Frontend scaffold from `create-next-app`, with `node_modules` present
- Phase 1 documentation

### Pending (Phase 1)
- [ ] Root `.env.example`
- [ ] Root `README.md`
- [ ] Run the frontend dev server, lint and build
- [ ] Apply the `node` workaround to `build`, `start` and `lint` if they fail
- [ ] Commit outstanding changes (the backend work is on `feat/phase-1-backend`, uncommitted, along with `requirements.txt`, `CLAUDE.md` and `docs/`)

### Planned (later phases, not started)
Database and authentication, resume management, job discovery, matching, AI document generation, application automation, tracking dashboard, and release hardening. See the roadmap in the root `CLAUDE.md`.
