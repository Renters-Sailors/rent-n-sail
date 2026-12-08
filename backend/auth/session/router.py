from typing import Annotated

from authtuna import settings
from authtuna.core.database import User
from authtuna.core.encryption import encryption_utils
from authtuna.helpers import get_remote_address
from authtuna.integrations import auth_service
from authtuna.integrations.fastapi_integration import get_current_user_optional
from fastapi import APIRouter, Depends, Request, Response
from pydantic import BaseModel

from auth.display_name import display_name

router = APIRouter(prefix="/session")


class SessionUser(BaseModel):
    username: str


@router.get("")
async def read_session(
    user: Annotated[User | None, Depends(get_current_user_optional)],
) -> SessionUser | None:
    """The signed-in user, or null, so signed-out visitors don't get an error."""
    return SessionUser(username=display_name(user)) if user else None


@router.delete("", status_code=204)
async def sign_out(request: Request, response: Response) -> None:
    session_token = request.cookies.get(settings.SESSION_TOKEN_NAME)
    session_data = (
        encryption_utils.decode_jwt_token(session_token) if session_token else None
    )
    if session_data and session_data.get("session"):
        await auth_service.sessions.terminate(
            session_data["session"], await get_remote_address(request)
        )
    response.delete_cookie(
        settings.SESSION_TOKEN_NAME,
        samesite=settings.SESSION_SAME_SITE,
        secure=settings.SESSION_SECURE,
        httponly=True,
        domain=settings.SESSION_COOKIE_DOMAIN,
    )
