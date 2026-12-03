from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_assign_requires_auth():
    response = client.put(
        "/signals/1/assign",
        json={}
    )

    assert response.status_code in [401, 403]


def test_start_work_requires_auth():
    response = client.put(
        "/signals/1/start-work",
        json={}
    )

    assert response.status_code in [401, 403]


def test_close_requires_auth():
    response = client.put(
        "/signals/1/close",
        json={}
    )

    assert response.status_code in [401, 403]
