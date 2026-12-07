import os

os.environ.setdefault("GROQ_API_KEY", "dummy-test-key")

from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_query_unknown_repo_returns_404():
    response = client.post(
        "/query",
        json={"repo_url": "https://github.com/example/nonexistent-repo-ci-check", "question": "What is this?"},
    )
    assert response.status_code == 404


def test_query_missing_fields_returns_422():
    response = client.post("/query", json={})
    assert response.status_code == 422
