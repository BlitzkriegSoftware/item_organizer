from fastapi import APIRouter, Form, status
from fastapi.responses import HTMLResponse

from typing import Annotated
from varname import nameof

from item_organizer.middleware.logging_route import LoggingRoute
from biz_logic.user_manager import UserManager
from app_logger.applogger import AppLogger
from page_helpers.content_helpers import ContentHelper

LoginRouter = APIRouter(prefix="/v1/login", tags=["login"], route_class=LoggingRoute)


@LoginRouter.post("")
async def login(
    iEmail: Annotated[str, Form()] = "",
    iPassword: Annotated[str, Form()] = "",
) -> HTMLResponse:
    if not iEmail:
        return HTMLResponse(
            content=f"Missing {nameof(iEmail)}",
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    if not iPassword:
        return HTMLResponse(
            content=f"Missing {nameof(iPassword)}",
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    try:
        UserManager.login(iEmail, iPassword)
    except Exception as ex:
        AppLogger.log_exception(nameof(login), ex)
        return HTMLResponse(
            content="Unauthorized",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    return HTMLResponse(
        content=ContentHelper.main_form(), status_code=status.HTTP_200_OK
    )
