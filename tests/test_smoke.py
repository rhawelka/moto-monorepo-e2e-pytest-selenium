import os


def test_application_loads(driver):
    base_url = os.getenv("BASE_URL", "http://localhost:3000")
    driver.get(base_url)

    assert driver.execute_script("return document.readyState") == "complete"
    assert driver.find_element("tag name", "body")
