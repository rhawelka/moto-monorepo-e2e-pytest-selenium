from config.settings import BASE_URL


def test_application_loads(driver):
    driver.get(BASE_URL)

    assert driver.execute_script("return document.readyState") == "complete"
    assert driver.find_element("tag name", "body")
