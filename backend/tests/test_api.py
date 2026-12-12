from fastapi.testclient import TestClient


def test_health_check(client: TestClient):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_get_rental_equipment_returns_200(client: TestClient):
    response = client.get("/rental_equipment")
    assert response.status_code == 200


def test_get_rental_equipment_returns_200_when_equipment_exists(client: TestClient):
    equipment_id = 1

    response = client.get(f"/rental_equipment/{equipment_id}")

    assert response.status_code == 200
    assert response.json()["id"] == equipment_id


def test_get_rental_equipment_returns_404_when_equipment_does_not_exist(
    client: TestClient,
):
    equipment_id = -1

    response = client.get(f"/rental_equipment/{equipment_id}")

    assert response.status_code == 404
