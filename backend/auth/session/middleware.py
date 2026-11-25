"""Keep the session cookie that a route sets or clears.

AuthTuna's session middleware appends its own rotated `session_token` cookie after the route
has run. Sign-in and registration set that cookie, and sign-out clears it, so the middleware's
header lands last and wins: a fresh session is replaced by the previous account, or a cleared
one comes back. Drop the duplicate and keep the route's header; ordinary requests still get
the middleware's rotation.
"""

from authtuna import settings
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response


class RouteSessionCookieMiddleware(BaseHTTPMiddleware):
    """Drops AuthTuna's duplicate of a session cookie the route already wrote."""

    async def dispatch(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        response = await call_next(request)
        prefix = f"{settings.SESSION_TOKEN_NAME}=".encode()
        kept: list[tuple[bytes, bytes]] = []
        route_wrote_cookie = False
        for name, value in response.raw_headers:
            if name == b"set-cookie" and value.startswith(prefix):
                if route_wrote_cookie:
                    continue
                route_wrote_cookie = True
            kept.append((name, value))
        response.raw_headers[:] = kept
        return response
