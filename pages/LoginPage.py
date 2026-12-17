
from selenium.webdriver.common.by import By


class LoginPage:

    # Locators
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver):
        self.driver = driver

    def enter_user_id(self, user_id):
        self.driver.find_element(*self.USER_ID).send_keys(user_id)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def click_reset(self):
        self.driver.find_element(*self.RESET_BUTTON).click()

    def get_page_title(self):
        return self.driver.title
