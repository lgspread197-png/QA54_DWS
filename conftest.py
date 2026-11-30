import logging
import re
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from utils.selenium_listener import EventSeleniumListener

# from utils.logger_config import setup_logging
from utils.logger_config import configure_logger
# setup_logging()

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"

@pytest.fixture
def driver():
    logger.info("Starting Chrome browser")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(0)
    driver.get("https://demowebshop.tricentis.com/")
    logger.info("DemoWebShop website opened")

    # yield driver
    yield EventFiringWebDriver(driver,EventSeleniumListener())

    # driver.quit()
    try:
        logger.info("Closing Chrome browser")
    finally:
        driver.quit()
# браузер будет закрываться после выполнения теста даже при возникновении исключения
# во время завершающего логирования

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item,"report_"+report.when,report)


@pytest.fixture(autouse=True)
def save_screenshot(request, driver):
    yield

    setup_report = getattr(request.node,"report_setup",None)
    call_report = getattr(request.node,"report_call",None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_test_name = re.sub(r'[<>:"/\\|?*]', "_", request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename
    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info("Screenshot saved: %s", screenshot_path)