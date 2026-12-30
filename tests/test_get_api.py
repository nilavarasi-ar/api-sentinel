from clients.api_client import APIClient
api_client = APIClient()

def test_get_single_post():
    response = api_client.get("/posts/1")
    assert response.status_code == 200

    response_data = response.json()
    assert response_data["id"] == 1

    print(response_data)


def test_get_all_posts():
    response = api_client.get("/posts")
    assert response.status_code == 200

    response_data = response.json()

    assert isinstance(response_data, list)
    assert len(response_data) > 0

    print("Total posts:", len(response_data))


def test_get_nonexistent_post():
    response = api_client.get("/posts/99999")
    assert response.status_code == 404

    print("Status Code:", response.status_code)
    print("Response Body:", response.json())


def test_validate_response_fields():
    response = api_client.get("/posts/1")
    assert response.status_code == 200

    response_data = response.json()

    expected_fields = ["userId", "id", "title", "body"]

    for field in expected_fields:
        assert field in response_data, f"Missing field: {field}"
        print(f"Field Validated: {field}")


def test_validate_response_data_types():
    response = api_client.get("/posts/1")
    assert response.status_code == 200

    response_data = response.json()

    assert type(response_data["userId"]) is int
    assert type(response_data["id"]) is int
    assert isinstance(response_data["title"], str)
    assert isinstance(response_data["body"], str)

    print("All response data types validated successfully")


def test_validate_content_type():
    response = api_client.get("/posts/1")
    
    assert response.status_code == 200

    content_type = response.headers["Content-Type"]

    assert content_type.split(";")[0].strip().lower() == "application/json"

    print("Content Type:", content_type)
