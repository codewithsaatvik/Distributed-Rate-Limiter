# 🚦 Distributed Rate Limiting API Gateway

A production-style **Distributed Rate Limiting API Gateway** built using **FastAPI**, **Redis (Valkey)**, **Docker**, and **Render**. The gateway protects backend APIs from abuse by enforcing configurable request limits using industry-standard **Token Bucket** and **Sliding Window** algorithms.

---

## 🌐 Live Demo

**Application:**  
https://distributed-rate-limiter-fz64.onrender.com

**Swagger Documentation:**  
https://distributed-rate-limiter-fz64.onrender.com/docs

---

## 📖 Overview

This project implements a custom API Gateway that intercepts every incoming request through middleware before it reaches the application endpoints.

Depending on the endpoint, the middleware applies one of two rate-limiting algorithms:

- **Token Bucket** – Suitable for general API endpoints while allowing short traffic bursts.
- **Sliding Window** – Provides stricter request limiting for authentication endpoints.

Redis acts as a centralized in-memory datastore, allowing multiple application instances to share rate-limiting state and making the solution scalable for distributed environments.

---

# ✨ Features

- Custom FastAPI middleware for request interception
- Token Bucket rate limiting
- Sliding Window rate limiting
- Redis-backed distributed request tracking
- Per-client IP rate limiting
- Per-endpoint configurable algorithms
- HTTP 429 responses for exceeded limits
- Dockerized deployment
- Cloud deployment on Render
- Interactive Swagger API documentation

---

# 🏗️ Architecture

```mermaid
flowchart TD

    A[Client] --> B[FastAPI Application]

    B --> C[Rate Limiter Middleware]

    C --> D{Select Algorithm}

    D -->|Token Bucket| E[Redis Hash]

    D -->|Sliding Window| F[Redis Sorted Set]

    E --> G[Allow / Reject]

    F --> G

    G -->|Allowed| H[API Endpoint]

    G -->|Rejected| I[HTTP 429 Too Many Requests]
```

---

# ⚙️ Tech Stack

- Python
- FastAPI
- Redis (Valkey)
- Docker
- Render
- Uvicorn
- Git
- GitHub

---

# 📁 Project Structure

```text
rate-limiter/
│
├── app/
│   ├── limiter/
│   │   ├── token_bucket.py
│   │   ├── sliding_window.py
│   │   └── rules.py
│   │
│   ├── middleware/
│   │   └── rate_limiter.py
│   │
│   ├── config.py
│   ├── redis_client.py
│   ├── main.py
│   └── __init__.py
│
├── tests/
│
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🚀 API Endpoints

| Endpoint | Method | Rate Limiting Algorithm |
|-----------|--------|-------------------------|
| `/` | GET | Token Bucket |
| `/users` | GET | Token Bucket |
| `/orders` | GET | Token Bucket |
| `/health` | GET | Token Bucket |
| `/login` | GET | Sliding Window |

---

# 🔄 Request Flow

1. Client sends an HTTP request.
2. FastAPI middleware intercepts the request.
3. Client IP address and endpoint are extracted.
4. Middleware selects the configured rate-limiting algorithm.
5. Redis stores and updates request state.
6. Request is either:
   - Forwarded to the API endpoint.
   - Rejected with **HTTP 429 Too Many Requests**.

---

# 🧠 Algorithms Used

## Token Bucket

Used for:

- `/`
- `/users`
- `/orders`
- `/health`

### How it works

- Every client owns a bucket with a fixed capacity.
- Each request consumes one token.
- Tokens are replenished at a constant rate.
- Requests are rejected when no tokens remain.

Redis Hash stores:

- Remaining Tokens
- Last Refill Timestamp

---

## Sliding Window

Used for:

- `/login`

### How it works

- Every request timestamp is stored in a Redis Sorted Set.
- Requests older than the configured time window are removed.
- If the number of requests exceeds the configured limit, the request is rejected.

Redis Sorted Set operations used:

- ZADD
- ZCARD
- ZREMRANGEBYSCORE
- EXPIRE

---

# 🐳 Running Locally

## Clone Repository

```bash
git clone https://github.com/jatin13aryan/distributed-rate-limiter.git

cd distributed-rate-limiter
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Activate it.

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Start Redis

If using Docker:

```bash
docker run -d --name redis-server -p 6379:6379 redis
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

Application runs at:

```
http://127.0.0.1:8000
```

Swagger:

```
http://127.0.0.1:8000/docs
```

---

# 🐳 Docker

Build Image

```bash
docker build -t distributed-rate-limiter .
```

Run Container

```bash
docker run -p 8000:8000 distributed-rate-limiter
```

---

# 📊 HTTP Responses

## Success

```http
HTTP/1.1 200 OK
```

---

## Rate Limited

```http
HTTP/1.1 429 Too Many Requests
```

Headers include:

- Retry-After
- X-RateLimit-Limit

---

# 🚀 Deployment

The application is deployed on **Render** with a managed **Redis (Valkey)** instance.

Live URL:

https://distributed-rate-limiter-fz64.onrender.com

Swagger UI:

https://distributed-rate-limiter-fz64.onrender.com/docs

---

# 🔮 Future Improvements

- Atomic Token Bucket implementation using Redis Lua scripts
- User/API key-based rate limiting
- Dynamic rate limit configuration
- Prometheus & Grafana monitoring
- Comprehensive unit and integration tests
- JWT authentication support

---

# 👨‍💻 Author

**Aryan Jateen**

GitHub: https://github.com/codewithsaatvik

LinkedIn: https://www.linkedin.com/in/satvik-singh-490852281/
