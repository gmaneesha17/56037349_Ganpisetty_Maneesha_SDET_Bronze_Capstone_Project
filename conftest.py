
# import pytest
# from selenium import webdriver
# from utilities.ConfigReader import ConfigReader


# @pytest.fixture
# def setup():

#     browser = ConfigReader.get_browser()

#     if browser == "chrome":
#         driver = webdriver.Chrome()

#     elif browser == "edge":
#         driver = webdriver.Edge()

#     else:
#         raise ValueError("Unsupported browser")

#     driver.maximize_window()
#     driver.get(ConfigReader.get_url())

#     yield driver

#     driver.quit()




import pytest
from pathlib import Path
from selenium import webdriver
from utilities.ConfigReader import ConfigReader

@pytest.fixture
def setup(request):
    browser = ConfigReader.get_browser()

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "edge":
        driver = webdriver.Edge()
    else:
        raise ValueError("Unsupported browser")

    driver.maximize_window()
    driver.get(ConfigReader.get_url())

    yield driver

    if request.node.rep_call.passed:
        screenshot_folder = Path("screenshots")
        screenshot_folder.mkdir(exist_ok=True)

        screenshot_name = request.node.name + ".png"
        driver.save_screenshot(str(screenshot_folder / screenshot_name))
    input("Press Enter to close browser...")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)