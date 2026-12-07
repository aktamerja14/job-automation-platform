# Phase 1 Setup Guide

## Overview
Phase 1 builds a runnable, testable skeleton for the frontend and backend, with no business features. Rules and completion criteria are in `CLAUDE.md` in this folder.

**Status: all work done, awaiting user confirmation.** The phase marker stays on Phase 1 until then.

> Verified: backend tests, Uvicorn with `--reload` (`/`, `/health`, `/docs`, `/redoc`, `/openapi.json`), and `npm run lint`, `build`, `dev` and `start` (home page returned 200). Not run: creating the virtual environment, `pip install` and `npm install` on a fresh clone.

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
├── .env.example
├── .gitignore
├── CLAUDE.md
├── README.md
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
| `.env.example` | Placeholders for the optional settings the code reads |
| `README.md` | What the project is and how to run it |
| `CLAUDE.md` | Project-wide rules, architecture and roadmap |
| `docs/phases/phase-1/` | Phase 1 rules and this guide |
| `backend/` | Python API |
| `backend/requirements.txt` | Pinned backend dependencies |
| `backend/.venv/` | Local virtual environment (ignored by Git) |
| `backend/app/` | Application package |
| `backend/app/__init__.py` | Marks `app` as a package; empty, which is fine |
| `backend/app/main.py` | Creates the FastAPI app with `GET /` and `GET /health` |
| `backend/app/config.py` | Settings (Pydantic Settings): `app_name`, overridable with the `APP_NAME` environment variable. No `.env` file is loaded |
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
git commit -m "docs: describe the change"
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

**An npm script fails with "Cannot find module" and a path cut off at the drive, such as `F:\next\dist\bin\next`.** npm runs scripts through `cmd.exe`, and the command shims in `node_modules\.bin` break on `&`. `lint` and `build` failed this way, so all four scripts in `package.json` (`dev`, `build`, `start`, `lint`) call their tool through `node`. Write new scripts the same way.

The same applies to tools run with `npx`. Moving the project to a path without `&` also solves it; recreate `backend\.venv` after moving, because a virtual environment stores absolute paths.

## Implementation status

### Completed
- Git repository; work is on `feat/phase-1-backend`
- Root `.gitignore`, `CLAUDE.md`, `README.md` and `.env.example`
- Backend virtual environment and pinned `backend/requirements.txt`
- Settings, `GET /` and `GET /health`, with passing tests
- Frontend scaffold from `create-next-app`; lint, build, dev and start work
- Phase 1 documentation

### Pending (Phase 1)
- [ ] Commit `README.md`, `.env.example`, `frontend/package.json` and this guide
- [ ] User confirms the phase is complete

### Planned (later phases, not started)
Database and authentication, resume management, job discovery, matching, AI document generation, application automation, tracking dashboard, and release hardening. See the roadmap in the root `CLAUDE.md`.
