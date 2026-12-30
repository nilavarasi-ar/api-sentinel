from clients.api_client import APIClient
from config.config import AUTH_BASE_URL

api_client = APIClient(base_url=AUTH_BASE_URL)


def test_generate_access_token():
    payload = {
        "username": "emilys",
        "password": "emilyspass"
    }
    response = api_client.post("/auth/login", payload)
    assert response.status_code == 200

    response_data = response.json()

    assert "accessToken" in response_data
    accessToken = response_data["accessToken"]

    assert isinstance(accessToken, str)
    assert len(accessToken) > 0

    print("Status Code:", response.status_code)
    print("Access token generated successfully")
    print("Token length:", len(accessToken))


def test_login_invalid_credentials():
    payload = {
        "username": "emilys",
        "password": "wrongpassword"
    }

    response = api_client.post("/auth/login", payload)
    print("Status Code:", response.status_code)

    assert response.status_code == 400

    response_data = response.json()

    assert response_data["message"] == "Invalid credentials"
    assert "accessToken" not in response_data

    print("Response Body:", response_data)
    print("Invalid credentials rejected successfully")


def test_access_api_with_valid_token():
    payload = {
        "username": "emilys",
        "password": "emilyspass"
    }

    login_response = api_client.post("/auth/login", payload)

    assert login_response.status_code == 200

    access_token = login_response.json()["accessToken"]

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    response = api_client.get("/auth/me", headers=headers)

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["username"] == payload["username"]

    print("Status Code:", response.status_code)
    print("Username:", response_data["username"])
    print("Protected API accessed successfully")


def test_access_api_with_invalid_token():
    headers = {
        "Authorization": "Bearer invalid_token"
    }

    response = api_client.get("/auth/me", headers=headers)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 401

    response_data = response.json()

    assert response_data["message"] == "Invalid/Expired Token!"
    assert "username" not in response_data

    print("Invalid token rejected successfully")


def test_access_api_without_token():
    response = api_client.get("/auth/me")

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 401

    response_data = response.json()

    assert "message" in response_data
    assert response_data["message"] == "Access Token is required"
    assert "username" not in response_data

    print("Request without token rejected successfully")