from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import WAIT_TIMEOUT


class DashboardPage:
    PROFILE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='User profile']")
    LOGOUT_MENU_ITEM = (By.CSS_SELECTOR, "button[role='menuitem']")

    def __init__(self, driver: WebDriver) -> None:
        self.wait = WebDriverWait(driver, WAIT_TIMEOUT)

    def logout(self) -> None:
        self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_BUTTON)
        ).click()
        self.wait.until(
            EC.element_to_be_clickable(self.LOGOUT_MENU_ITEM)
        ).click()
