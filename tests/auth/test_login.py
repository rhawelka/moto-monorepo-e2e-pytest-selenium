from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import BASE_URL, WAIT_TIMEOUT
from pages.login_page import LoginPage


def test_admin_login_redirects_to_dashboard(driver, login_credentials):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(**login_credentials)

    dashboard_url = f"{BASE_URL.rstrip('/')}/dashboard/overview"
    WebDriverWait(driver, WAIT_TIMEOUT).until(EC.url_to_be(dashboard_url))

    assert driver.current_url == dashboard_url
