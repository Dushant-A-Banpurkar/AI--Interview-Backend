from contextlib import asynccontextmanager
from fastapi import FastAPI
from database.database import engine
from models.user import Base
from routes.auth import router as auth_router

@asynccontextmanager
async def lifespan(app:FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield






app=FastAPI(lifespan=lifespan)
app.include_router(auth_router) 