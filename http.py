"""
2XX, successes
- 200, ok
- 201, created (e.g. after POSTing)
- 204, no content (e.g. after DELETEing)

4XX, client errors
- 400, bad request (malformed input, missing params)
- 401, unauthorized (e.g. "who are you")
- 403, forbidden (e.g. "you don't have permission")
- 404, not found (e.g. invalid endpoint)
- 429, too many requests (e.g. rate limit)

5XX, server errors
- 500, internal server error (e.g. generic server crash)
- 503, service unavailable (e.g. server is down)
- 504, gateway timeout (e.g. server is overloaded)
"""

import requests
from pydantic import BaseModel


class RequestSchema(BaseModel):
    pass


class ResponseSchema(BaseModel):
    pass


def func() -> None:
    pass


def _get(url: str) -> None:
    response = requests.get(url)
    status = response.status_code
    resp = response.json()
    headers = response.headers


def _post(url: str, headers: dict, payload: dict) -> None:
    response = requests.post(url, headers=headers, json=payload)


if __name__ == "__main__":
    func()
