import logging
import allure
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)

VALID_EMAIL = "manuel11@gmail.com"
VALID_PASSWORD = "Manuel12345$"

INVALID_EMAIL = "manuelgmail.com"
INVALID_PASSWORD = "WrongPassword123$"

UNREGISTERED_EMAIL = "unknown_user_987654@gmail.com"


@allure.title("Successful login with valid credentials")
@allure.description("User successfully logs in with valid email and password")
@allure.feature("LOGIN")
@allure.story("Positive login")
def test_login_success(driver):
    logger.info("Test login with valid credentials")
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.log_in(VALID_EMAIL, VALID_PASSWORD)

    assert login_page.get_account_link_text() is not None, \
        "Login was not successful"

    assert not login_page.is_login_error_shown(timeout=2), \
        "Login error was displayed"


@allure.title("Login with invalid password")
@allure.description("User cannot log in with an incorrect password")
@allure.feature("LOGIN")
@allure.story("Negative login")
def test_login_invalid_password(driver):
    logger.info("Test login with invalid password")
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.log_in(VALID_EMAIL, INVALID_PASSWORD)

    assert login_page.is_password_error_shown(), \
        "Password error was not displayed"


@allure.title("Login with invalid email")
@allure.description("User cannot log in with an invalid email format")
@allure.feature("LOGIN")
@allure.story("Negative login")
def test_login_invalid_email(driver):
    logger.info("Test login with invalid email")
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.log_in(INVALID_EMAIL, VALID_PASSWORD)

    assert login_page.is_email_error_shown(), \
        "Email validation error was not displayed"


@allure.title("Login with unregistered email")
@allure.description("User cannot log in with an email that is not registered")
@allure.feature("LOGIN")
@allure.story("Negative login")
def test_login_unregistered_email(driver):
    logger.info("Test login with unregistered email")
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.log_in(UNREGISTERED_EMAIL, VALID_PASSWORD)

    assert login_page.is_no_customer_error_shown(), \
        "No customer account error was not displayed"


@allure.title("Login with empty email")
@allure.description("Login validation when the email field is empty")
@allure.feature("LOGIN")
@allure.story("Negative login")
def test_login_empty_email(driver):
    logger.info("Test login with empty email")
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.log_in("", VALID_PASSWORD)

#     assert login_page.is_email_error_shown(), \
#         "Email validation error was not displayed"
    assert login_page.is_no_customer_error_shown(), \
        "No customer account error was not displayed"


@allure.title("Login with empty password")
@allure.description("Login validation when the password field is empty")
@allure.feature("LOGIN")
@allure.story("Negative login")
def test_login_empty_password(driver):
    logger.info("Test login with empty password")
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.log_in(VALID_EMAIL, "")

    assert login_page.is_login_error_shown(), \
        "Login error was not displayed"


@allure.title("Login with empty email and password")
@allure.description("Login validation when both email and password fields are empty")
@allure.feature("LOGIN")
@allure.story("Negative login")
def test_login_empty_email_password(driver):
    logger.info("Test login with empty email and password")
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.log_in("", "")

    assert login_page.is_login_error_shown(), \
        "Login error was not displayed"