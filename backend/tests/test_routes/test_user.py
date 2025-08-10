
def test_create_user(client):
    data = {"email": "testusercreate@gmail.com", "password": "testpassword"}
    response = client.post("/user/", json=data)
    assert response.status_code == 201
    assert response.json()["email"] == "testusercreate@gmail.com"