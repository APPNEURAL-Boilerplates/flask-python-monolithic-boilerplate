from flask.testing import FlaskClient


def test_root_returns_welcome_response(client: FlaskClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["ok"] is True
    assert data["service"] == "flask-python-monolithic-boilerplate"
    assert data["message"] == "Flask monolithic API is running"


def test_health_returns_service_metadata(client: FlaskClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["ok"] is True
    assert data["status"] == "healthy"
    assert data["service"] == "flask-python-monolithic-boilerplate"


def test_ready_returns_ready(client: FlaskClient) -> None:
    response = client.get("/api/v1/ready")
    assert response.status_code == 200
    data = response.get_json()
    assert data["ok"] is True
    assert data["status"] == "ready"


def test_not_found_returns_json_error(client: FlaskClient) -> None:
    response = client.get("/unknown")
    assert response.status_code == 404
    data = response.get_json()
    assert data["ok"] is False
    assert data["error"]["code"] == "NOT_FOUND"
