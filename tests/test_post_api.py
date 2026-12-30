from clients.api_client import APIClient
api_client = APIClient()


def test_validate_post_response_values():
    payload = {
        "title": "API Sentinel",
        "body": "REST API Automation Testing",
        "userId": 1
    }
    response = api_client.post("/posts", payload)

    assert response.status_code == 201

    response_data = response.json()

    assert response_data["title"] == payload["title"]
    assert response_data["body"] == payload["body"]
    assert response_data["userId"] == payload["userId"]

    print("Request and response values matched successfully")


def test_create_post():
    payload = {
        "title": "API Sentinel",
        "body": "REST API Automation Testing",
        "userId": 1
    }

    response = api_client.post("/posts", payload)
    assert response.status_code == 201

    print("Status Code:", response.status_code)
    print("Response Body:", response.json())


def test_validate_generated_id():
    payload = {
        "title": "API Sentinel",
        "body": "REST API Automation Testing",
        "userId": 1
    }
    response = api_client.post("/posts", payload)
    assert response.status_code == 201

    response_data = response.json()

    assert "id" in response_data
    assert type(response_data["id"]) is int
    assert response_data["id"] > 0

    print("Generated Resource ID:", response_data["id"])


def test_validate_post_data_types():
    payload = {
        "title": "API Sentinel",
        "body": "REST API Automation Testing",
        "userId": 1
    }
    response = api_client.post("/posts", payload)

    assert response.status_code == 201

    response_data = response.json()

    assert isinstance(response_data["title"], str)
    assert isinstance(response_data["body"], str)
    assert type(response_data["userId"]) is int
    assert type(response_data["id"]) is int

    print("All POST response data types validated successfully")


def test_validate_post_content_type():
    payload = {
        "title": "API Sentinel",
        "body": "REST API Automation Testing",
        "userId": 1
    }
    response = api_client.post("/posts", payload)

    assert response.status_code == 201

    request_content_type = response.request.headers["Content-Type"]
    response_content_type = response.headers["Content-Type"]

    assert request_content_type.split(";")[0].strip().lower() == "application/json"
    assert response_content_type.split(";")[0].strip().lower() == "application/json"

    print("Request Content Type:", request_content_type)
    print("Response Content Type:", response_content_type)

    