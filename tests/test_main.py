from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert "docs" in r.json()["message"].lower()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    data = r.json()
    assert data["status"] == "ok"
    assert "version" in data
    assert data["uptime_seconds"] >= 0


def test_echo():
    r = client.get("/echo/hello-world")
    assert r.status_code == 200
    assert r.json()["message"] == "hello-world"


def test_echo_special_chars():
    r = client.get("/echo/test-123")
    assert r.status_code == 200
