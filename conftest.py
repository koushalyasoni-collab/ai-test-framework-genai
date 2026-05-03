import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    yield driver
    driver.quit()