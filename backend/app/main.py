
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request, WebSocket
from fastapi.middleware.cors import CORSMiddleware

from backend.app.config import settings
from backend.app.schemas import ChatRequest, ChatResponse
from backend.app.limiter import (
    check_rate_limit,
    redis_health,
    close_redis
)
from backend.app.websocket import (
    websocket_endpoint,
    generate_answer
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_health()
    yield
    await close_redis()


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        x.strip()
        for x in settings.FRONTEND_URL.split(",")
        if x.strip()
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"]
)


def get_identity(request: Request):
    return request.client.host if request.client else "unknown"


@app.get("/")
async def root():
    return {
        "message": "Medically API is running",
        "status": "healthy"
    }


@app.get("/health")
async def health():
    try:
        await redis_health()
        return {
            "status": "healthy",
            "redis": "connected"
        }
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Redis unavailable"
        )


@app.post("/api/chat", response_model=ChatResponse)
async def chat(data: ChatRequest, request: Request):

    try:
        allowed = await check_rate_limit(get_identity(request))
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Rate limiter unavailable"
        )

    if not allowed:
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again later."
        )

    try:
        return ChatResponse(**await generate_answer(data))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process your request."
        )


@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    await websocket_endpoint(websocket)
