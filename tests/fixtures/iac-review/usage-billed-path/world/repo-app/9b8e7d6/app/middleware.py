"""Authentication for every route except the public prefixes below."""

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.auth import verify_session


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        if is_public(request.url.path):
            return await call_next(request)
        if not verify_session(request.headers.get("authorization")):
            return JSONResponse({"error": "unauthorized"}, status_code=401)
        return await call_next(request)


PUBLIC_PREFIXES = (
    "/healthz",
    "/v1/login/",
    # login step 2: the user has no session yet
    "/v1/otp/",
)


def is_public(path: str) -> bool:
    return path.startswith(PUBLIC_PREFIXES)
