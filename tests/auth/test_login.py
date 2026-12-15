from urllib.parse import urlparse

import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import BASE_URL, TEST_EMAIL, WAIT_TIMEOUT
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

LOGIN_FAILED_TEXT = "Login failed. Check your email and password."
DASHBOARD_URL = f"{BASE_URL.rstrip('/')}/dashboard/overview"


def wait_for_dashboard(driver):
    WebDriverWait(driver, WAIT_TIMEOUT).until(EC.url_contains("/dashboard"))
    assert urlparse(driver.current_url).path.startswith("/dashboard")


@pytest.mark.parametrize(
    "identifier_type",
    [
        pytest.param("email", id="email"),
        pytest.param("username", id="username"),
    ],
)
def test_login_with_valid_credentials(driver, login_credentials, identifier_type):
    login_page = LoginPage(driver)
    login_page.open()
    if identifier_type == "email":
        if not TEST_EMAIL:
            pytest.fail("Set TEST_EMAIL in .env to run the email-login case.")
        identifier = TEST_EMAIL
    else:
        identifier = login_credentials["email_or_username"]

    login_page.login(
        identifier,
        login_credentials["password"],
    )

    WebDriverWait(driver, WAIT_TIMEOUT).until(EC.url_to_be(DASHBOARD_URL))

    assert driver.current_url == DASHBOARD_URL
    assert driver.execute_script(
        "return window.localStorage.getItem('access_token');"
    )
    assert driver.execute_script(
        "return window.localStorage.getItem('user');"
    )


@pytest.mark.parametrize(
    ("identifier", "password"),
    [
        pytest.param(
            "nonexistent@example.com",
            "incorrect-password",
            id="nonexistent-user",
        ),
        pytest.param(
            TEST_EMAIL or None,
            "definitely-wrong-password",
            id="incorrect-password",
        ),
    ],
)
def test_invalid_credentials_show_generic_error(
    driver,
    login_credentials,
    identifier,
    password,
):
    if identifier is None:
        identifier = login_credentials["email_or_username"]

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(identifier, password)

    error = WebDriverWait(driver, WAIT_TIMEOUT).until(
        EC.visibility_of_element_located(LoginPage.ERROR_ALERT)
    )

    assert error.text.strip() == LOGIN_FAILED_TEXT
    assert driver.current_url == LoginPage.URL


def test_empty_login_fields_show_validation_without_redirect(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.submit()

    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    email_error = wait.until(
        EC.visibility_of_element_located(LoginPage.EMAIL_REQUIRED_ERROR)
    )
    password_error = wait.until(
        EC.visibility_of_element_located(LoginPage.PASSWORD_REQUIRED_ERROR)
    )

    assert email_error.is_displayed()
    assert password_error.is_displayed()
    assert driver.current_url == LoginPage.URL


def test_inactive_account_cannot_log_in(driver, inactive_login_credentials):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(**inactive_login_credentials)

    error = WebDriverWait(driver, WAIT_TIMEOUT).until(
        EC.visibility_of_element_located(LoginPage.ERROR_ALERT)
    )

    assert error.text.strip() == LOGIN_FAILED_TEXT
    assert driver.current_url == LoginPage.URL


def test_session_survives_refresh_and_logout_clears_session(
    driver,
    login_credentials,
):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(
        login_credentials["email_or_username"],
        login_credentials["password"],
    )
    wait_for_dashboard(driver)

    token_before_refresh = driver.execute_script(
        "return window.localStorage.getItem('access_token');"
    )
    assert token_before_refresh

    driver.refresh()
    wait_for_dashboard(driver)

    token_after_refresh = driver.execute_script(
        "return window.localStorage.getItem('access_token');"
    )
    assert token_after_refresh == token_before_refresh

    DashboardPage(driver).logout()
    WebDriverWait(driver, WAIT_TIMEOUT).until(EC.url_to_be(LoginPage.URL))

    assert driver.current_url == LoginPage.URL
    assert driver.execute_script(
        "return window.localStorage.getItem('access_token');"
    ) is None
    assert driver.execute_script(
        "return window.localStorage.getItem('user');"
    ) is None


def test_protected_address_redirects_to_login_without_session(driver):
    login_page = LoginPage(driver)
    login_page.open()

    driver.delete_all_cookies()
    driver.execute_script(
        "window.localStorage.clear();"
        "window.sessionStorage.clear();"
    )

    protected_url = f"{BASE_URL.rstrip('/')}/dashboard"
    driver.get(protected_url)

    wait = WebDriverWait(driver, WAIT_TIMEOUT)
    wait.until(EC.url_to_be(LoginPage.URL))

    assert driver.current_url == LoginPage.URL
    assert "/dashboard" not in driver.current_url

    login_heading = wait.until(
        EC.visibility_of_element_located(LoginPage.WELCOME_HEADING)
    )

    assert login_heading.is_displayed()
