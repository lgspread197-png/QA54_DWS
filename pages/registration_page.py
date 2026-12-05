import logging
import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class RegistrationPage(BasePage):
    REGISTRATION_LINK = (By.XPATH, "//a[normalize-space()='Register']")

    GENDERS = {
        "male": (By.ID, "gender-male"),
        "female": (By.ID, "gender-female"),
    }

    FIRST_NAME_INPUT = (By.ID, "FirstName")
    LAST_NAME_INPUT = (By.ID, "LastName")
    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "ConfirmPassword")
    BUTTON_REGISTRATION = (By.ID, "register-button")

    REGISTRATION_INFO = (By.CSS_SELECTOR, "div.header-links a.account")

    "___________________________________"

    EMAIL_ERROR = (By.CSS_SELECTOR, "span[data-valmsg-for='Email']")
    PASSWORD_ERROR = (By.CSS_SELECTOR, "span[data-valmsg-for='Password']")
    CONFIRM_PASSWORD_ERROR = (By.CSS_SELECTOR, "span[data-valmsg-for='ConfirmPassword']")
    EXISTED_EMAIL_ERROR = (By.CSS_SELECTOR, "div[class='validation-summary-errors'] ul li")
    FIRST_NAME_ERROR = (By.CSS_SELECTOR, "span[data-valmsg-for='FirstName']")
    LAST_NAME_ERROR = (By.CSS_SELECTOR, "span[data-valmsg-for='LastName']")

    VALIDATION_SUMMARY = (By.CSS_SELECTOR, ".validation-summary-errors")


    # def __init__(self, driver):
    #     self.driver = driver

    @allure.step("Open registration page")
    def open_registration_page(self):
        # self.driver.find_element(*self.REGISTRATION_LINK).click()
        logger.info("Opening registration page")
        self.click(self.REGISTRATION_LINK)

    @allure.step("Select gender")
    def fill_gender(self, gender):
        gender = gender.lower()

        if gender not in self.GENDERS:
            raise ValueError("Gender must be male or female")

        # self.driver.find_element(*self.GENDERS[gender]).click()
        logger.info("Selecting gender")
        self.click(self.GENDERS[gender])

    @allure.step("Enter first name")
    def fill_first_name(self, firstname):
        # self.driver.find_element(*self.FIRST_NAME_INPUT).clear()
        # self.driver.find_element(*self.FIRST_NAME_INPUT).send_keys(firstname)
        logger.info("Filling first name")
        self.fill_text_input(self.FIRST_NAME_INPUT, firstname)

    @allure.step("Enter last name")
    def fill_last_name(self, lastname):
        # self.driver.find_element(*self.LAST_NAME_INPUT).clear()
        # self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(lastname)
        logger.info("Filling last name")
        self.fill_text_input(self.LAST_NAME_INPUT, lastname)

    @allure.step("Enter email")
    def fill_email_field(self, email):
        # self.driver.find_element(*self.EMAIL_INPUT).clear()
        # self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)
        logger.info("Filling email")
        self.fill_text_input(self.EMAIL_INPUT, email)

    @allure.step("Enter password")
    def fill_password_field(self, password):
        # self.driver.find_element(*self.PASSWORD_INPUT).clear()
        # self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        logger.info("Filling password")
        self.fill_text_input(self.PASSWORD_INPUT, password)

    @allure.step("Confirm password")
    def fill_password_confirmation_field(self, confirm_password):
        # self.driver.find_element(*self.CONFIRM_PASSWORD_INPUT).clear()
        # self.driver.find_element(*self.CONFIRM_PASSWORD_INPUT).send_keys(confirm_password)
        logger.info("Filling password confirmation")
        self.fill_text_input(self.CONFIRM_PASSWORD_INPUT, confirm_password)

    @allure.step("Click registration button")
    def click_on_registration_button(self):
        # self.driver.find_element(*self.BUTTON_REGISTRATION).click()
        logger.info("Clicking registration button")
        self.click(self.BUTTON_REGISTRATION)

    def is_registration_info_displayed(self) -> bool:
        # try:
        #     WebDriverWait(self.driver, timeout=10).until(
        #         EC.visibility_of_element_located(self.REGISTRATION_INFO)
        #     )
        #     return True
        # except TimeoutException:
        #     return False
        return self.is_element_shown(self.REGISTRATION_INFO)

    # def get_email_error(self):
    #     error = WebDriverWait(self.driver, timeout=10).until(
    #         expected_conditions.visibility_of_element_located(self.EMAIL_ERROR)
    #     )
    #     return error.text
    #
    # def get_password_error(self):
    #     error = WebDriverWait(self.driver, timeout=10).until(
    #         expected_conditions.visibility_of_element_located(self.PASSWORD_ERROR)
    #     )
    #     return error.text
    #
    # def get_confirm_password_error(self):
    #     error = WebDriverWait(self.driver, timeout=10).until(
    #         expected_conditions.visibility_of_element_located(self.CONFIRM_PASSWORD_ERROR)
    #     )
    #     return error.text
    #
    # def get_existed_email_error(self):
    #     error = WebDriverWait(self.driver, timeout=10).until(
    #         expected_conditions.visibility_of_element_located(self.EXISTED_EMAIL_ERROR)
    #     )
    #     return error.text

    def get_field_error(self, locator) -> str | None:
        # element = WebDriverWait(self.driver, timeout=10).until(
        #     EC.visibility_of_element_located(locator)
        # )
        # return element.text
        return self.get_element_text(locator)

    def get_validation_summary(self) -> str | None:
        # element = WebDriverWait(self.driver, timeout=10).until(
        #     EC.visibility_of_element_located(self.VALIDATION_SUMMARY)
        # )
        # return element.text
        return self.get_element_text(self.VALIDATION_SUMMARY)