
from utilities.ConfigReader import ConfigReader
from utilities.ExcelUtils import ExcelUtils
from pages.LoginPage import LoginPage
from pages.HomePage import HomePage

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_page_title(setup):
    login = LoginPage(setup)

    assert login.get_page_title() == ConfigReader.get_login_title()


def test_login_page_elements(setup):
    login = LoginPage(setup)

    assert setup.find_element(*login.USER_ID).is_displayed()
    assert setup.find_element(*login.PASSWORD).is_displayed()
    assert setup.find_element(*login.LOGIN_BUTTON).is_displayed()
    assert setup.find_element(*login.RESET_BUTTON).is_displayed()


def test_successful_login(setup):
    user_id, password = ExcelUtils.read_credentials()

    login = LoginPage(setup)
    login.enter_user_id(user_id)
    login.enter_password(password)
    login.click_login()

    wait = WebDriverWait(setup, 15)

    assert wait.until(
        lambda driver: driver.title == ConfigReader.get_home_title()
    )


def test_manager_page(setup):
    user_id, password = ExcelUtils.read_credentials()

    login = LoginPage(setup)
    login.enter_user_id(user_id)
    login.enter_password(password)
    login.click_login()

    wait = WebDriverWait(setup, 15)

    assert wait.until(
        lambda driver: driver.title == ConfigReader.get_home_title()
    )

    home = HomePage(setup)
    assert home.get_page_title() == ConfigReader.get_home_title()


def test_home_page_elements(setup):
    user_id, password = ExcelUtils.read_credentials()

    login = LoginPage(setup)
    login.enter_user_id(user_id)
    login.enter_password(password)
    login.click_login()

    wait = WebDriverWait(setup, 15)

    manager = wait.until(
        EC.visibility_of_element_located((By.LINK_TEXT, "Manager"))
    )

    new_customer = wait.until(
        EC.visibility_of_element_located((By.LINK_TEXT, "New Customer"))
    )

    assert manager.is_displayed()
    assert new_customer.is_displayed()
