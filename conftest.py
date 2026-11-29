import logging
import pytest
from selenium import webdriver

from utils.logger_config import setup_logging
setup_logging()

logger = logging.getLogger(__name__)

@pytest.fixture
def driver():
    logger.info("Starting Chrome browser")
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(0)
    driver.get("https://demowebshop.tricentis.com/")
    logger.info("DemoWebShop website opened")

    yield driver

    # driver.quit()
    try:
        logger.info("Closing Chrome browser")
    finally:
        driver.quit()
# браузер будет закрываться после выполнения теста даже при возникновении исключения
# во время завершающего логирования