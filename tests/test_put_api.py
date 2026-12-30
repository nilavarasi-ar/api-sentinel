from clients.api_client import APIClient
api_client = APIClient()

def test_update_post():
    payload = {
        "id": 1,
        "title": "Updated API Sentinel",
        "body": "PUT API Automation Testing",
        "userId": 1
    }
    response = api_client.put("/posts/1", payload)
    assert response.status_code == 200

    response_data = response.json()

    print("Status Code:", response.status_code)
    print("Request Payload:", payload)
    print("Response Body:", response_data)


def test_validate_put_response_values():
    payload = {
        "id": 1,
        "title": "Updated API Sentinel",
        "body": "PUT API Automation Testing",
        "userId": 1
    }
    response = api_client.put("/posts/1", payload)

    assert response.status_code == 200

    response_data = response.json()

    assert response_data["title"] == payload["title"]
    assert response_data["body"] == payload["body"]
    assert response_data["userId"] == payload["userId"]

    print("Updated response values matched successfully")


def test_validate_put_resource_id():
    resource_id = 1

    payload = {
        "id": resource_id,
        "title": "Updated API Sentinel",
        "body": "PUT API Automation Testing",
        "userId": 1
    }
    response = api_client.put(f"/posts/{resource_id}", payload)

    assert response.status_code == 200

    response_data = response.json()

    assert "id" in response_data
    assert type(response_data["id"]) is int
    assert response_data["id"] == resource_id

    print("Expected Resource ID:", resource_id)
    print("Actual Resource ID:", response_data["id"])
    print("Resource ID remains unchanged")


def test_update_nonexistent_post():
    resource_id = 99999

    payload = {
        "id": resource_id,
        "title": "Invalid Resource Update",
        "body": "Negative PUT API Testing",
        "userId": 1
    }
    response = api_client.put(f"/posts/{resource_id}", payload)

    assert response.status_code == 404

    response_data = response.json()

    assert response_data == {}

    print("Status Code:", response.status_code)
    print("Response Body:", response_data)
    print("Nonexistent resource update rejected successfully")


def test_validate_put_data_types():
    payload = {
        "id": 1,
        "title": "Updated API Sentinel",
        "body": "PUT API Automation Testing",
        "userId": 1
    }
    response = api_client.put("/posts/1", payload)

    assert response.status_code == 200

    response_data = response.json()

    assert type(response_data["id"]) is int
    assert isinstance(response_data["title"], str)
    assert isinstance(response_data["body"], str)
    assert type(response_data["userId"]) is int

    print("All PUT response data types validated successfully")


def test_validate_put_content_type():
    payload = {
        "id": 1,
        "title": "Updated API Sentinel",
        "body": "PUT API Automation Testing",
        "userId": 1
    }

    response = api_client.put("/posts/1", payload)
    assert response.status_code == 200

    request_content_type = response.request.headers["Content-Type"]
    response_content_type = response.headers["Content-Type"]

    assert request_content_type.split(";")[0].strip().lower() == "application/json"
    assert response_content_type.split(";")[0].strip().lower() == "application/json"

    print("Request Content Type:", request_content_type)
    print("Response Content Type:", response_content_type)

