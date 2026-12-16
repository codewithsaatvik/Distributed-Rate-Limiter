from fastapi import FastAPI

from app.middleware.rate_limiter import RateLimiterMiddleware

app = FastAPI(
    title="Distributed Rate Limiting API Gateway",
    version="1.0.0",
)

app.add_middleware(RateLimiterMiddleware)


@app.get("/")
def root():
    return {"message": "Rate Limiting API Gateway is running!"}

@app.get("/login")
def login():
    return {
        "message": "Login endpoint"
    }


@app.get("/users")
def users():
    return {
        "users": [
            "Alice",
            "Bob",
            "Charlie",
        ]
    }


@app.get("/orders")
def orders():
    return {
        "orders": [
            101,
            102,
            103,
        ]
    }


@app.get("/health")
def health():
    return {"status": "healthy"}