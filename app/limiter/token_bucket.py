import time
from app.redis_client import redis_client


class TokenBucket:
    def __init__(self, capacity: int, refill_rate: float):
        self.capacity = capacity
        self.refill_rate = refill_rate

    def allow_request(self, key: str):
        now = time.time()

        bucket = redis_client.hgetall(key)

        if not bucket:
            redis_client.hset(
                key,
                mapping={
                    "tokens": self.capacity - 1,
                    "last_refill": now,
                },
            )
            redis_client.expire(key, 3600)
            return True

        tokens = float(bucket["tokens"])
        last_refill = float(bucket["last_refill"])

        elapsed = now - last_refill

        tokens = min(
            self.capacity,
            tokens + elapsed * self.refill_rate,
        )

        if tokens < 1:
            redis_client.hset(
                key,
                mapping={
                    "tokens": tokens,
                    "last_refill": now,
                },
            )
            return False

        tokens -= 1

        redis_client.hset(
            key,
            mapping={
                "tokens": tokens,
                "last_refill": now,
            },
        )

        return True