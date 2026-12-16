def test_user_list(client):
    path = "/api/v1/users/"
    assert client.get(path).json() == []
    expected = {}
    for name in ("Ivan", "Petr"):
        data = {"name": name, "age": 20, "male": True}
        response = client.post(path, json=data)
        assert response.status_code == 201
        expected[response.json()] = data
    response = client.get(path)
    assert response.status_code == 200
    assert len(response.json()) == 2
    for user in response.json():
        user_id = user.pop("id")
        assert user == expected.pop(user_id)
    assert not expected
