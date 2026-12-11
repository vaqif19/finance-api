import time
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Response
import database
from routers import records


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    await database.init_db()
    yield


app = FastAPI(title="Personal Financial Records API", lifespan=lifespan)


@app.middleware("http")
async def log_requests(request: Request, call_next) -> Response:
    start_time: float = time.perf_counter()
    response: Response = await call_next(request)
    duration: float = time.perf_counter() - start_time
    print(f"{request.method} {request.url.path} -> {response.status_code} ({duration:.4f}s)")
    return response


app.include_router(records.router)
