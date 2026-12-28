from starlette.testclient import TestClient

from src.main import app


def test_homepage() -> None:
    with TestClient(app) as client:
        response = client.get("/")

        assert response.status_code == 200
        assert b"Hello" in response.content
        assert b'<html lang="en">' in response.content
