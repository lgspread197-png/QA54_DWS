from selenium.webdriver.common.by import By
import logging
import allure
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class LoginPage(BasePage):

    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    EMAIL_INPUT: tuple[str, str] = (By.ID, "Email")
    PASSWORD_INPUT: tuple[str, str] = (By.ID, "Password")
    REMEMBER_ME_BOX: tuple[str, str] = (By.ID, "RememberMe")
    LOGIN_BUTTON: tuple[str, str] = (By.CSS_SELECTOR, "[type='submit'][value='Log in']")
    ACCOUNT_LINK: tuple[str, str] = (By.CSS_SELECTOR, "div.header-links a.account")

    LOGIN_ERROR: tuple[str, str] = (By.XPATH, "//span[contains(text(), 'Login was unsuccessful')]")
    EMAIL_ERROR: tuple[str, str] = (By.XPATH, "//span[text()='Please enter a valid email address.']")
    PASSWORD_ERROR: tuple[str, str] = (By.XPATH, "//li[contains(text(), 'credentials provided are incorrect')]")
    NO_CUSTOMER_ERROR: tuple[str, str] = (By.XPATH, "//li[contains(text(), 'No customer account')]")

    @allure.step("Open login page")
    def open_login_page(self):
        logger.info("Opening login page")
        self.click(self.LOGIN_LINK)

    @allure.step("Enter email")
    def fill_email_input(self, email):
        logger.info("Filling email")
        self.fill_text_input(self.EMAIL_INPUT, email)

    @allure.step("Enter password")
    def fill_password_input(self, password):
        self.fill_text_input(self.PASSWORD_INPUT, password)

    @allure.step("Click Login button")
    def click_login_button(self):
        logger.info("Clicking login button")
        self.click(self.LOGIN_BUTTON)

    @allure.step("Select Remember me option")
    def check_remember_me(self):
        self.click(self.REMEMBER_ME_BOX)

    @allure.step("Submit login form")
    def log_in(self, email, password):
        self.fill_email_input(email)
        self.fill_password_input(password)
        self.click_login_button()

    def get_account_link_text(self) -> str | None:
        return self.get_element_text(self.ACCOUNT_LINK)

    def is_email_error_shown(self) -> bool:
        return self.is_element_shown(self.EMAIL_ERROR)

    def is_password_error_shown(self) -> bool:
        return self.is_element_shown(self.PASSWORD_ERROR)

    def is_login_error_shown(self, timeout=BasePage.TIME_OUT) -> bool:
        return self.is_element_shown(self.LOGIN_ERROR, timeout)

    def is_no_customer_error_shown(self) -> bool:
        return self.is_element_shown(self.NO_CUSTOMER_ERROR)
