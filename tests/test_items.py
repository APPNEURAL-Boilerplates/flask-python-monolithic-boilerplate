from flask.testing import FlaskClient


def test_list_items_starts_empty(client: FlaskClient) -> None:
    response = client.get("/api/v1/items")
    assert response.status_code == 200
    data = response.get_json()
    assert data["ok"] is True
    assert data["data"] == []


def test_create_item(client: FlaskClient) -> None:
    response = client.post(
        "/api/v1/items",
        json={"name": "Demo item", "description": "Created in test"},
    )
    assert response.status_code == 201
    data = response.get_json()
    assert data["ok"] is True
    assert data["data"]["id"]
    assert data["data"]["name"] == "Demo item"
    assert data["data"]["description"] == "Created in test"


def test_get_item(client: FlaskClient) -> None:
    create_response = client.post("/api/v1/items", json={"name": "Demo item"})
    item_id = create_response.get_json()["data"]["id"]

    response = client.get(f"/api/v1/items/{item_id}")
    assert response.status_code == 200
    assert response.get_json()["data"]["id"] == item_id


def test_get_missing_item_returns_404(client: FlaskClient) -> None:
    response = client.get("/api/v1/items/missing-id")
    assert response.status_code == 404
    data = response.get_json()
    assert data["ok"] is False
    assert data["error"]["code"] == "NOT_FOUND"


def test_invalid_item_payload_returns_422(client: FlaskClient) -> None:
    response = client.post("/api/v1/items", json={"name": ""})
    assert response.status_code == 422
    data = response.get_json()
    assert data["ok"] is False
    assert data["error"]["code"] == "VALIDATION_ERROR"
