from utils.self_healing_locator import find_element

class LoginPage:

    USERNAME = [("id", "username"), ("css selector", "input#username")]
    PASSWORD = [("id", "password"), ("css selector", "input#password")]
    LOGIN_BTN = [("id", "signInBtn"), ("xpath", "//input[@value='Sign In']")]

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password):
        find_element(self.driver, self.USERNAME).send_keys(username)
        find_element(self.driver, self.PASSWORD).send_keys(password)
        find_element(self.driver, self.LOGIN_BTN).click()