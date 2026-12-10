from fastapi import APIRouter, status 
from fastapi.responses import JSONResponse
from sqlalchemy import text 
from sqlalchemy.exc import SQLAlchemyError 

from app.db.session import SessionDep 

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check(session: SessionDep) -> JSONResponse:
    try: 
        await session.execute(text("SELECT 1"))
    except(SQLAlchemyError, OSError):
        return JSONResponse(
            status_code = status.HTTP_503_SERVICE_UNAVAILABLE, 
            content = {"status": "unavialable","db": "unavailable"}
        )
    return JSONResponse(
        status_code = status.HTTP_200_OK,
        content = {"status": "available", "db": "available"}
    )