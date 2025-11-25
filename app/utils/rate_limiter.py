
import time
from collections import defaultdict
from typing import Dict, List, Tuple
from fastapi import Request, HTTPException, status
from threading import Lock


class RateLimiter:

    def __init__(self, max_requests: int = 10, window_seconds: int = 60):

        self.max_requests = max_requests
        self.window_seconds = window_seconds

        self._requests: Dict[str, List[float]] = defaultdict(list)
        self._lock = Lock()

    def _get_client_identifier(self, request: Request) -> str:

        forwarded = request.headers.get("X-Forwarded-For")
        if forwarded:
            return forwarded.split(",")[0].strip()

        if request.client:
            return request.client.host

        return "unknown"

    def _clean_old_requests(self, identifier: str, current_time: float) -> None:

        cutoff_time = current_time - self.window_seconds
        self._requests[identifier] = [
            timestamp for timestamp in self._requests[identifier]
            if timestamp > cutoff_time
        ]

    def is_allowed(self, request: Request) -> Tuple[bool, dict]:

        identifier = self._get_client_identifier(request)
        current_time = time.time()

        with self._lock:
            self._clean_old_requests(identifier, current_time)

            request_count = len(self._requests[identifier])

            if self._requests[identifier]:
                oldest_request = min(self._requests[identifier])
                reset_time = int(oldest_request + self.window_seconds)
            else:
                reset_time = int(current_time + self.window_seconds)

            remaining = max(0, self.max_requests - request_count)

            rate_limit_info = {
                "limit": self.max_requests,
                "remaining": remaining,
                "reset": reset_time,
            }

            if request_count >= self.max_requests:
                return False, rate_limit_info

            self._requests[identifier].append(current_time)
            rate_limit_info["remaining"] = remaining - 1

            return True, rate_limit_info

    async def __call__(self, request: Request) -> None:

        allowed, rate_info = self.is_allowed(request)

        if not allowed:
            retry_after = rate_info["reset"] - int(time.time())
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail={
                    "error": "Rate limit exceeded",
                    "message": f"Too many requests. Please try again in {retry_after} seconds.",
                    "limit": rate_info["limit"],
                    "reset": rate_info["reset"],
                },
                headers={
                    "X-RateLimit-Limit": str(rate_info["limit"]),
                    "X-RateLimit-Remaining": str(rate_info["remaining"]),
                    "X-RateLimit-Reset": str(rate_info["reset"]),
                    "Retry-After": str(retry_after),
                },
            )


# Global rate limiter instance for the employee endpoint
# Allow 20 requests per minute (60 seconds)
employee_rate_limiter = RateLimiter(max_requests=5, window_seconds=60)
