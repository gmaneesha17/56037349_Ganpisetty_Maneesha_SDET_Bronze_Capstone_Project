
from selenium.webdriver.common.by import By


class HomePage:

    MANAGER_ID = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver

    def get_page_title(self):
        return self.driver.title

    def click_manager(self):
        self.driver.find_element(*self.MANAGER_ID).click()

    def click_new_customer(self):
        self.driver.find_element(*self.NEW_CUSTOMER).click()
