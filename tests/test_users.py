def test_create_user(client):
    response = client.post("/users/", json={
        "username": "rohit",
        "password": "1234"
    })
    assert response.status_code == 200