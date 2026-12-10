from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import BASE_URL, WAIT_TIMEOUT


class LoginPage:
    """Page Object for the login form shown in the supplied HTML."""

    URL = f"{BASE_URL.rstrip('/')}/login"

    EMAIL_OR_USERNAME_INPUT = (By.CSS_SELECTOR, "input[formcontrolname='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[formcontrolname='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "form button[type='submit']")
    SHOW_PASSWORD_BUTTON = (
        By.CSS_SELECTOR,
        "button[aria-label='Show password'], button[aria-label='Hide password']",
    )
    WELCOME_HEADING = (
        By.XPATH,
        "//*[contains(normalize-space(), 'Welcome back')]",
    )
    ERROR_ALERT = (By.CSS_SELECTOR, "[role='alert']")
    EMAIL_REQUIRED_ERROR = (
        By.XPATH,
        "//*[normalize-space()='Email is required']",
    )
    PASSWORD_REQUIRED_ERROR = (
        By.XPATH,
        "//*[normalize-space()='Password is required']",
    )
    GOOGLE_BUTTON = (
        By.XPATH,
        "//button[normalize-space(.)='Continue with Google']",
    )
    REGISTER_LINK = (By.CSS_SELECTOR, "a[href='/register']")

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_TIMEOUT)

    def open(self) -> None:
        self.driver.get(self.URL)

    def login(self, email_or_username: str, password: str) -> None:
        identity_input = self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_OR_USERNAME_INPUT)
        )
        password_input = self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )

        identity_input.clear()
        identity_input.send_keys(email_or_username)
        password_input.clear()
        password_input.send_keys(password)

        self.submit()

    def submit(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable(self.SUBMIT_BUTTON)
        ).click()

    def toggle_password_visibility(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable(self.SHOW_PASSWORD_BUTTON)
        ).click()

    def continue_with_google(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable(self.GOOGLE_BUTTON)
        ).click()

    def open_registration(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable(self.REGISTER_LINK)
        ).click()
