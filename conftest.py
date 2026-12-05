import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import HEADLESS, PAGE_LOAD_TIMEOUT

pytest_plugins = ("fixtures.test_data",)


@pytest.fixture
def driver():
    options = Options()

    if HEADLESS:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1440,1000")
    options.add_experimental_option("detach", True)

    browser = webdriver.Chrome(options=options)
    browser.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

    yield browser

    browser.quit()
