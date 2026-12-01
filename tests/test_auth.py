def test_create_token(client):

    auth_data = {
    "username": "admin",
    "password": "password123"
      }

    response=client.create_token(auth_data)

    assert response.status_code==200
    assert "token" in response.json()

    