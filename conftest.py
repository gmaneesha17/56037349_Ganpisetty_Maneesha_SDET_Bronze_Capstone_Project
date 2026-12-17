
import pytest
from selenium import webdriver
from utilities.ConfigReader import ConfigReader


@pytest.fixture(params=ConfigReader.get_browsers())
def setup(request):

    browser = request.param

    print(f"\nStarting browser: {browser.upper()}")

    if browser == "chrome":
        driver = webdriver.Chrome()

    elif browser == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.maximize_window()
    driver.get(ConfigReader.get_url())

    yield driver

    input("\nPress Enter to close the browser...")

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, "rep_" + report.when, report)
