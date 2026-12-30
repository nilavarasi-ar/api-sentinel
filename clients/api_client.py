import requests
from config.config import BASE_URL, TIMEOUT


class APIClient:

    def __init__(self, base_url=BASE_URL, timeout=TIMEOUT):
        self.base_url = base_url
        self.timeout = timeout

    def get(self, endpoint, headers=None):
        return requests.get(
            f"{self.base_url}{endpoint}",
            headers=headers,
            timeout=self.timeout
        )

    def post(self, endpoint, payload, headers=None):
        return requests.post(
            f"{self.base_url}{endpoint}",
            json=payload,
            headers=headers,
            timeout=self.timeout
        )

    def put(self, endpoint, payload, headers=None):
        return requests.put(
            f"{self.base_url}{endpoint}",
            json=payload,
            headers=headers,
            timeout=self.timeout
        )

    def patch(self, endpoint, payload, headers=None):
        return requests.patch(
            f"{self.base_url}{endpoint}",
            json=payload,
            headers=headers,
            timeout=self.timeout
        )

    def delete(self, endpoint, headers=None):
        return requests.delete(
            f"{self.base_url}{endpoint}",
            headers=headers,
            timeout=self.timeout
        )