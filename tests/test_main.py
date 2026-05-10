from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_returns_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert isinstance(r.json()["uptime_seconds"], float)


def test_echo():
    r = client.get("/echo/hello-world")
    assert r.status_code == 200
    assert r.json()["message"] == "hello-world"


def test_echo_special_chars():
    r = client.get("/echo/test-123")
    assert r.status_code == 200
    assert "received_at" in r.json()


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert "docs" in r.json()["message"].lower()
