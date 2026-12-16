import pytest

URL = "/api/v1/users"
USER = {"name": "Ivan Ivanov", "age": 21, "male": True}


@pytest.fixture
def user_id(client):
    response = client.post(URL + "/", json=USER)
    assert response.status_code == 201
    return response.json()


def test_get_existed_user(client, user_id):
    response = client.get(f"{URL}/{user_id}")
    assert response.status_code == 200
    assert response.json() == {"id": user_id, **USER}


def test_get_unexisted_user(client):
    response = client.get(f"{URL}/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user(client):
    response = client.post(URL + "/", json={"name": "Ivan", "age": 22})
    assert response.status_code == 201
    assert client.get(URL + "/").json() == [
        {"id": response.json(), "name": "Ivan", "age": 22, "male": True}
    ]


def test_invalid_age(client):
    data = {**USER, "age": "invalid"}
    assert client.post(URL + "/", json=data).status_code == 422
    assert client.get(URL + "/").json() == []


def test_update_user(client, user_id):
    path = f"{URL}/{user_id}"
    changes = {"name": "Petr", "male": False}
    response = client.put(path, json=changes)
    assert response.status_code == 204
    assert response.content == b""
    assert client.get(path).json() == {"id": user_id, **USER, **changes}


def test_delete_user(client, user_id):
    response = client.delete(URL, params={"user_id": user_id})
    assert response.status_code == 204
    assert response.content == b""
    deleted = client.get(f"{URL}/{user_id}")
    assert deleted.status_code == 404
    assert deleted.json() == {"detail": "User not found"}
