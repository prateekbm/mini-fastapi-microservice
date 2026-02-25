def test_login(client):
    client.post("/users/", json={
        "username": "test",
        "password": "1234"
    })

    response = client.post("/auth/login", json={
        "username": "test",
        "password": "1234"
    })

    assert response.status_code == 200
    assert "access_token" in response.json()