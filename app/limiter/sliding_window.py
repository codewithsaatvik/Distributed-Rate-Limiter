import time
from app.redis_client import redis_client


class SlidingWindow:
    def __init__(self, limit: int, window_size: int):
        self.limit = limit
        self.window_size = window_size

    def allow_request(self, key: str):
        now = time.time()

        pipe = redis_client.pipeline()

        pipe.zremrangebyscore(key, 0, now - self.window_size)
        pipe.zcard(key)
        pipe.zadd(key, {str(now): now})
        pipe.expire(key, self.window_size)

        _, count, _, _ = pipe.execute()

        return count < self.limit