import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from uuid import uuid4

import pytest

from config.settings import (
    TEST_API_BASE_URL,
    TEST_PASSWORD,
    TEST_USERNAME,
)


@pytest.fixture
def login_credentials() -> dict[str, str]:
    if not TEST_USERNAME or not TEST_PASSWORD:
        pytest.fail(
            "Set TEST_USERNAME and TEST_PASSWORD in .env before running the "
            "login tests."
        )

    return {
        "email_or_username": TEST_USERNAME,
        "password": TEST_PASSWORD,
    }


def _post_json(
    url: str,
    payload: dict[str, object],
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, object]]:
    request_headers = {"Content-Type": "application/json"}
    if headers:
        request_headers.update(headers)

    request = Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=request_headers,
        method="POST",
    )

    try:
        with urlopen(request, timeout=15) as response:
            response_body = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        pytest.fail(
            f"Test API request to {url} failed with HTTP {error.code}.",
            pytrace=False,
        )
    except URLError as error:
        pytest.fail(
            f"Cannot reach the local test API at {url}: {error.reason}",
            pytrace=False,
        )

    if not isinstance(response_body, dict):
        pytest.fail(f"Test API returned an invalid JSON object for {url}.")

    return response.status, response_body


@pytest.fixture(scope="session")
def inactive_login_credentials() -> dict[str, str]:
    api_url = urlsplit(TEST_API_BASE_URL)
    if (
        api_url.scheme != "http"
        or api_url.hostname not in {"localhost", "127.0.0.1", "::1"}
        or api_url.username
        or api_url.password
    ):
        pytest.fail(
            "Inactive test users may only be created through a local HTTP "
            "test API (localhost, 127.0.0.1 or ::1)."
        )

    if not TEST_USERNAME or not TEST_PASSWORD:
        pytest.fail(
            "Set TEST_USERNAME and TEST_PASSWORD to an administrator account "
            "for the local test API."
        )

    login_status, login_response = _post_json(
        f"{TEST_API_BASE_URL}/auth/login",
        {"email": TEST_USERNAME, "password": TEST_PASSWORD},
    )
    if login_status != 200:
        pytest.fail(
            f"Admin login to the test API returned HTTP {login_status}."
        )

    access_token = login_response.get("access_token")
    if not isinstance(access_token, str) or not access_token:
        pytest.fail("Admin login response did not contain an access token.")

    unique_id = uuid4().hex[:12]
    username = f"selenium-inactive-{unique_id}"
    password = uuid4().hex
    create_status, create_response = _post_json(
        f"{TEST_API_BASE_URL}/users",
        {
            "username": username,
            "email": f"{username}@example.test",
            "password": password,
            "role": "USER",
            "status": "SUSPENDED",
            "permissions": ["INCIDENTS_READ", "INCIDENTS_UPDATE"],
        },
        {"Authorization": f"Bearer {access_token}"},
    )
    if create_status != 201:
        pytest.fail(
            f"Creating the inactive test user returned HTTP {create_status}."
        )

    created_user = create_response.get("user", create_response)
    if (
        not isinstance(created_user, dict)
        or created_user.get("status") != "SUSPENDED"
    ):
        pytest.fail("The test API did not create a SUSPENDED user.")

    return {"email_or_username": username, "password": password}
