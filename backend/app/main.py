from collections.abc import AsyncGenerator 
from contextlib import asynccontextmanager
from fastapi import FastAPI 

from app.core.config import get_settings
from app.db.session import engine

from app.modules.health.router import router as health_router

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # startup code
    
    yield 
    await engine.dispose() # shutdown code
    
    
def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        lifespan=lifespan
    )
    app.include_router(health_router)
    return app

app = create_app()