import json
import pytest
from pages.login_page import LoginPage

def load_test_data():
    with open("data/testcases.json") as f:
        return json.load(f)


@pytest.mark.parametrize("tc", load_test_data())
def test_login(tc, driver):
    page = LoginPage(driver)

    page.login(tc["username"], tc["password"])

    if tc["expected_result"] == "success":
        assert "Shop" in driver.title
    else:
        assert "Incorrect" in driver.page_source