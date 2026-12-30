import pytest
from clients.api_client import APIClient
api_client = APIClient()

def test_partial_update_post():
    payload = {
        "title": "Updated using PATCH"
    }
    response = api_client.patch("/posts/1", payload)
    assert response.status_code == 200

    response_data = response.json()

    print("Status Code:", response.status_code)
    print("Request Payload:", payload)
    print("Response Body:", response_data)


def test_validate_patch_updated_value():
    payload = {
        "title": "Updated using PATCH"
    }
    response = api_client.patch("/posts/1", payload)
    assert response.status_code == 200

    response_data = response.json()
    assert response_data["title"] == payload["title"]

    print("Expected Title:", payload["title"])
    print("Actual Title:", response_data["title"])
    print("PATCH updated field validated successfully")


def test_validate_patch_unchanged_fields():
    # Retrieve original data
    get_response = api_client.get("/posts/1")
    assert get_response.status_code == 200

    original_data = get_response.json()

    # Update title using PATCH
    payload = {
        "title": "Updated using PATCH"
    }
    patch_response = api_client.patch("/posts/1", payload)
    assert patch_response.status_code == 200

    updated_data = patch_response.json()

    # Validate updated field
    assert updated_data["title"] == payload["title"]

    # Validate unchanged fields
    assert updated_data["id"] == original_data["id"]
    assert updated_data["userId"] == original_data["userId"]
    assert updated_data["body"] == original_data["body"]

    print("Title updated successfully")
    print("ID remains unchanged")
    print("User ID remains unchanged")
    print("Body remains unchanged")
    print("All unchanged fields validated successfully")


@pytest.mark.xfail(
    reason="Demo API returns 200 for nonexistent PATCH resource; expected 404 is not supported by observed behaviour",
    strict=True
)
def test_patch_nonexistent_post():

    resource_id = 99999

    payload = {
        "title": "Invalid PATCH Update"
    }
    response = api_client.patch(f"/posts/{resource_id}", payload)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 404
