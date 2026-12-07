from fastapi import FastAPI

from app.config import settings

app = FastAPI(title=settings.app_name)


@app.get("/")
async def read_root() -> dict[str, str]:
    return {"message": settings.app_name}


@app.get("/health")
async def read_health() -> dict[str, str]:
    return {"status": "ok"}
