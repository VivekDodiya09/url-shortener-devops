import os
import sys

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "backend")
    )
)

os.environ["DATABASE_URL"] = "sqlite:///./test_urls.db"

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "URL Shortener API is running"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_shorten_url():
    response = client.post(
        "/shorten",
        json={
            "url": "https://www.google.com"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["original_url"] == "https://www.google.com"
    assert "short_code" in data
    assert len(data["short_code"]) == 6


def test_redirect():
    response = client.post(
        "/shorten",
        json={
            "url": "https://www.google.com"
        }
    )

    short_code = response.json()["short_code"]

    response = client.get(
        f"/{short_code}",
        follow_redirects=False
    )

    assert response.status_code == 307
    assert response.headers["location"] == "https://www.google.com"


def test_invalid_short_code():
    response = client.get("/does-not-exist")

    assert response.status_code == 404