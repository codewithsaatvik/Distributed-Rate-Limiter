from starlette.middleware.base import BaseHTTPMiddleware
from fastapi.responses import JSONResponse

from app.config import TOKEN_BUCKET_CAPACITY
from app.limiter.rules import get_limiter


class RateLimiterMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        client_ip = request.client.host

        limiter = get_limiter(request.url.path)

        key = f"rate_limit:{request.url.path}:{client_ip}"

        allowed = limiter.allow_request(key)

        if not allowed:
            response = JSONResponse(
                status_code=429,
                content={"detail": "Rate limit exceeded"},
            )

            response.headers["X-RateLimit-Limit"] = str(TOKEN_BUCKET_CAPACITY)
            response.headers["X-RateLimit-Remaining"] = "0"
            response.headers["Retry-After"] = "1"

            return response

        response = await call_next(request)

        response.headers["X-RateLimit-Limit"] = str(TOKEN_BUCKET_CAPACITY)
        response.headers["X-RateLimit-Remaining"] = "TODO"
        response.headers["Retry-After"] = "1"

        return response