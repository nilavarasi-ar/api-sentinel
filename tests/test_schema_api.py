from jsonschema import validate
from clients.api_client import APIClient

api_client = APIClient()


def test_get_response_schema():

    response = api_client.get("/posts/1")

    assert response.status_code == 200

    response_data = response.json()

    post_schema = {
        "type": "object",
        "properties": {
            "id": {"type": "integer"},
            "userId": {"type": "integer"},
            "title": {"type": "string"},
            "body": {"type": "string"}
        },
        "required": ["id", "userId", "title", "body"]
    }

    validate(instance=response_data, schema=post_schema)

    print("GET response schema validated successfully")
