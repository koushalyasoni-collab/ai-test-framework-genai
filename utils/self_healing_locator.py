def find_element(driver, locators):
    for by, value in locators:
        try:
            return driver.find_element(by, value)
        except Exception:
            continue
    raise Exception(f"Element not found: {locators}")