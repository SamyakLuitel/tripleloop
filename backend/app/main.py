from fastapi import APIRouter, status 
from fastapi.responses import JSONResponse
from sqlalchemy.orm import text 
from sqlalchemy.exc import SQLAlchemyError 

from app.db.session import SessionDep 

router = APIRouter(tags=["heath"])


@router.get("/health")
async def health_check(session:SessionDep) -> JSONResponse:
    try: 
        result = await session.execute(text("SELECT 1"))
    except(SQLAlchemyError, OSError):
        return JSONResponse(
            statsus_code = status.HTTP_503_SERVICE_UNAVAILABLE, 
            content = {"status": "unavialable","db": "unavailable"}
        )
    return JSONResponse(
        status_code = status.HTTP_200_OK,
        content = {"status": "available", "db": "available"}
    )