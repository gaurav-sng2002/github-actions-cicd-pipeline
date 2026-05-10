import os
import platform
import time
from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="CI/CD Pipeline Demo", version="1.0.0")
START_TIME = time.time()


class HealthResponse(BaseModel):
    status: str
    version: str
    uptime_seconds: float
    python_version: str
    timestamp: str


class EchoResponse(BaseModel):
    message: str
    received_at: str


@app.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(
        status="ok",
        version=os.getenv("APP_VERSION", "1.0.0"),
        uptime_seconds=round(time.time() - START_TIME, 2),
        python_version=platform.python_version(),
        timestamp=datetime.now(timezone.utc).isoformat(),
    )


@app.get("/echo/{message}", response_model=EchoResponse)
def echo(message: str):
    return EchoResponse(message=message, received_at=datetime.now(timezone.utc).isoformat())


@app.get("/")
def root():
    return {"message": "GitHub Actions CI/CD Pipeline Demo. See /docs."}
