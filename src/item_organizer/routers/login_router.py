from pathlib import Path

from fastapi import APIRouter, Form, HTTPException, status

from typing import Annotated
from varname import nameof

from item_organizer.middleware.logging_route import LoggingRoute
from src.biz_logic.user_manager import UserManager
from src.app_logger.applogger import AppLogger
from src.page_helpers.content_helpers import ContentHelper

LoginRouter = APIRouter(prefix="/v1/login", tags=["login"], route_class=LoggingRoute)

PROJECT_ROOT = Path(__file__).resolve().parents[3]


@LoginRouter.post("/")
async def login(
    iEmail: Annotated[str, Form()],
    iPassword: Annotated[str, Form()],
    status_code=status.HTTP_200_OK,
) -> str:
    if not iEmail:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=f"Missing {nameof(iEmail)}"
        )

    if not iPassword:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Missing {nameof(iPassword)}",
        )

    try:
        UserManager.login(iEmail, iPassword)
    except Exception as ex:
        AppLogger.log_exception(nameof(login), ex)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized"
        )

    return ContentHelper.main_form()
