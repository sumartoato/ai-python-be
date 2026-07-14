from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.db import async_session
from app.repository import seed_admin


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: seed admin user
    async with async_session() as db:
        await seed_admin(db)
    yield


app = FastAPI(
    title="AI Python BE — JWT Auth (MariaDB)",
    description="FastAPI backend dengan JWT authentication + MariaDB",
    version="2.0.0",
    lifespan=lifespan,
)

from app.routes.auth import router as auth_router  # noqa: E402

app.include_router(auth_router)


@app.get("/")
def root():
    return {"message": "AI Python BE is running 🚀", "docs": "/docs"}
