import pytest
import yaml
import os
from utilities.driver_factory import DriverFactory
from utilities.logger import get_logger
from utilities.helpers import read_json
from utilities.screenshot_helper import take_screenshot

@pytest.fixture(scope="session")
def config():
    return yaml.safe_load(open("./config/config.yaml"))

@pytest.fixture(scope="function")
def driver(request, config):
    logger = get_logger("test")
    df = DriverFactory(browser=config.get("browser"))
    driver = df.get_driver()
    driver.get(config.get("base_url"))

    yield driver

    if request.node.rep_call.failed:
        try:
            name = request.node.name
            path = take_screenshot(driver, name)
            logger.error(f"Test failed. Screenshot saved to: {path}")
        except Exception as e:
            logger.exception("Failed to take screenshot: %s", e)
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
