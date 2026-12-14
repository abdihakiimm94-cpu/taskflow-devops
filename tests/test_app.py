import pytest
from app import app, tasks


@pytest.fixture
def client():
    app.config["TESTING"] = True
    tasks.clear()

    with app.test_client() as test_client:
        yield test_client

    tasks.clear()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_tasks(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json == []


def test_create_task(client):
    response = client.post(
        "/tasks", json={"title": "Test task"}
    )
    assert response.status_code == 201
    assert response.json["title"] == "Test task"
    assert response.json["completed"] is False


def test_complete_task(client):
    created = client.post(
        "/tasks", json={"title": "Test task"}
    )
    task_id = created.json["id"]

    response = client.patch(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json["completed"] is True


def test_invalid_title(client):
    response = client.post("/tasks", json={})
    assert response.status_code == 400


def test_task_not_found(client):
    response = client.patch("/tasks/999")
    assert response.status_code == 404


def test_metrics(client):
    client.get("/health")
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"taskflow_http_requests_total" in response.data
    assert b"taskflow_http_request_duration_seconds" in response.data
