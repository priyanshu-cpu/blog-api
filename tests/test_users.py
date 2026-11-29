def test_register_user(client, user_data):
    response = client.post("/register", json=user_data)

    assert response.status_code == 201

    data = response.json()

    assert isinstance(data["id"], int)
    assert data["username"] == user_data["username"]
    assert data["email"] == user_data["email"]
    assert "password" not in data
    assert "hashed_password" not in data


def test_duplicate_email(client, registered_user):

    response = client.post(
        "/register",
        json=registered_user
    )

    assert response.status_code == 409


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Home"}


def test_login_success(client, registered_user):
    response = client.post("/login", json={
        "username": registered_user["username"],
        "password": registered_user["password"]
    })

    assert response.status_code == 200

    token = response.json()

    assert isinstance(token, str)

    assert token != ""

def test_login_wrong_pass(client, registered_user):
    response = client.post("/login", json={
        "username": registered_user["username"],
        "password": "wrong-pass"
    })

    assert response.status_code == 401
    assert response.json()["detail"] == "password is not correct!"