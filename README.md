# Job Application Automation Platform

An AI-powered platform that will help a user find suitable jobs, tailor application material from their real profile and resume, and fill in applications with browser automation. The user stays in control of what is submitted.

**Current state:** Phase 1 (foundation) is complete. There is a FastAPI backend with health endpoints and a starter Next.js frontend; none of the features above exist yet. See the roadmap in [CLAUDE.md](CLAUDE.md).

## Requirements
- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- Node.js and npm (checked with Node 24)

Commands are for Windows PowerShell, starting from the project root. If your path contains spaces or `&`, quote it.

## Backend

Run all backend commands from `backend\`. uv creates and manages `backend\.venv`, so no activation is needed.

```powershell
cd backend
uv sync --locked
uv run uvicorn app.main:app --reload
```

The API runs at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs.

Tests, from `backend\`:

```powershell
uv run python -m pytest
```

## Frontend

```powershell
cd frontend
npm install        # first time only
npm run dev        # http://localhost:3000
```

Checks and production run, from `frontend\`:

```powershell
npm run lint
npm run build
npm run start      # after a build
```

## Configuration
Nothing is required. [.env.example](.env.example) lists the optional settings; set them as environment variables.

## More
[Phase 1 setup guide](docs/phases/phase-1/setup.md): file layout, Git conventions and troubleshooting.
