import requests

import config


class JsonPlaceholderClient:
    def __init__(self, base_url: str | None = None, timeout: int | None = None) -> None:
        self.base_url = (base_url or config.BASE_URL).rstrip("/")
        self.timeout = timeout or config.REQUEST_TIMEOUT
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def get_user(self, user_id: int) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/users/{user_id}",
            timeout=self.timeout,
        )

    def create_user(self, payload: dict) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/users",
            json=payload,
            timeout=self.timeout,
        )

    def update_user(self, user_id: int, payload: dict) -> requests.Response:
        return self.session.put(
            f"{self.base_url}/users/{user_id}",
            json=payload,
            timeout=self.timeout,
        )
