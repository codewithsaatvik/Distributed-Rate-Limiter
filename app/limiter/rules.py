from app.limiter.token_bucket import TokenBucket
from app.limiter.sliding_window import SlidingWindow


token_bucket = TokenBucket(
    capacity=10,
    refill_rate=1,
)

sliding_window = SlidingWindow(
    limit=5,
    window_size=10,
)


def get_limiter(path: str):
    if path.startswith("/login"):
        return sliding_window

    return token_bucket