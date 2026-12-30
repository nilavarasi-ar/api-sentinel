from clients.api_client import APIClient

api_client = APIClient()

def test_delete_existing_post():
    resource_id = 1
    response = api_client.delete(f"/posts/{resource_id}")
    assert response.status_code == 200

    print("Resource ID:", resource_id)
    print("Status Code:", response.status_code)
    print("Response Body:", response.text)


def test_validate_delete_response_body():
    response = api_client.delete("/posts/1")
    assert response.status_code == 200

    response_data = response.json()

    assert isinstance(response_data, dict)
    assert response_data == {}

    print("Status Code:", response.status_code)
    print("Response Body:", response_data)
    print("DELETE response body validated successfully")


def test_delete_nonexistent_post():
    resource_id = 99999
    response = api_client.delete(f"/posts/{resource_id}")
    assert response.status_code == 200

    response_data = response.json()
    assert response_data == {}

    print("Resource ID:", resource_id)
    print("Status Code:", response.status_code)
    print("Response Body:", response_data)
    print("Nonexistent resource DELETE behaviour validated successfully")

