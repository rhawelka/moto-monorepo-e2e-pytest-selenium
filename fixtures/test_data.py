import pytest

from config.settings import TEST_PASSWORD, TEST_USERNAME


@pytest.fixture
def login_credentials() -> dict[str, str]:
    if not TEST_USERNAME or not TEST_PASSWORD:
        pytest.fail(
            "Set TEST_USERNAME and TEST_PASSWORD in .env before using "
            "the login_credentials fixture."
        )

    return {
        "email_or_username": TEST_USERNAME,
        "password": TEST_PASSWORD,
    }
