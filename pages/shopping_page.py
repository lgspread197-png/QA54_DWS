import logging
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

logger = logging.getLogger(__name__)

class ShoppingPage(BasePage):
    BASE_PAGE = (By.CSS_SELECTOR, "[alt='Tricentis Demo Web Shop']")
    ADD_TO_CART = (By.XPATH, "(//input[@value='Add to cart'])[2]")
    SHOP_CART = (By.CSS_SELECTOR, "[class='cart-label']")

    QTY_IN_CART = (By.XPATH, "//input[contains(@class, 'qty-input')]")
    UPDATE_CART_BUTTON = (By.NAME, "updatecart")

    AGREE_TERM_OF_USE_CHECK_BOX = (By.ID, "termsofservice")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    BILLING_ADDRESS_HEADER = (By.CSS_SELECTOR, "#opc-billing h2")
    SELECT_BILLING_NEW_ADDRESS = (By.ID, "billing-address-select")
    SELECT_BILLING_COUNTRY = (By.ID, "BillingNewAddress_CountryId")
    SELECT_BILLING_CITY = (By.ID, "BillingNewAddress_City")
    SELECT_BILLING_ADDRESS1 = (By.ID, "BillingNewAddress_Address1")
    SELECT_BILLING_POSTAL_CODE = (By.ID, "BillingNewAddress_ZipPostalCode")
    SELECT_BILLING_PHONE_NUMBER = (By.ID, "BillingNewAddress_PhoneNumber")

    BILLING_BUTTON_CONTINUE = (By.XPATH, "//input[@onclick='Billing.save()']")

    SHIPPING_ADDRESS_BUTTON = (By.XPATH, "//input[@onclick='Shipping.save()']")
    CHOOSE_SHIPPING_METHOD_GROUND = (By.CSS_SELECTOR, "label[for='shippingoption_0']")
    SHIPPING_METHOD_BUTTON = (By.CSS_SELECTOR, "input[class='button-1 shipping-method-next-step-button']")

    PAYMENT_METHOD_HEADER = (By.CSS_SELECTOR, "#opc-payment_method h2")
    PAYMENT_INFO_HEADER = (By.CSS_SELECTOR, "#opc-payment_info h2")
    PAYMENT_CASH_ON_DELIVERY = (By.ID, "paymentmethod_0")
    PAYMENT_METHOD_BUTTON_CONTINUE = (By.CSS_SELECTOR, "input.payment-method-next-step-button")

    PAYMENT_INFO_BUTTON_CONTINUE = (By.CSS_SELECTOR, "input.payment-info-next-step-button")
    CONFIRM_ORDER_BUTTON = (By.CSS_SELECTOR, "input.confirm-order-next-step-button")
    ORDER_COMPLETED_MESSAGE = (By.CSS_SELECTOR, ".order-completed .title strong")

    @allure.step("Open main page")
    def click_page_button(self):
        self.click(self.BASE_PAGE)

    @allure.step("Add product to cart")
    def click_add_to_cart(self):
        logger.info("Adding product to cart")
        self.click(self.ADD_TO_CART)

    @allure.step("Open shopping cart")
    def open_shop_cart(self):
        logger.info("Opening shopping cart")
        self.click(self.SHOP_CART)

    @allure.step("Set product quantity")
    def set_quantity(self, quantity):
        self.fill_text_input(self.QTY_IN_CART, quantity)

    # def get_quantity(self):
    #     return self.driver.find_element(
    #         *self.QTY_IN_CART
    #     ).get_attribute("value")

    def get_quantity(self):
        element = WebDriverWait(self.driver, self.TIME_OUT).until(
            EC.visibility_of_element_located(self.QTY_IN_CART)
        )
        return element.get_attribute("value")

    @allure.step("Update shopping cart")
    def click_update_cart(self):
        self.click(self.UPDATE_CART_BUTTON)

    @allure.step("Accept terms of service")
    def fill_check_box(self):
        self.click(self.AGREE_TERM_OF_USE_CHECK_BOX)

    @allure.step("Proceed to checkout")
    def checkout_button(self):
        logger.info("Proceeding to checkout")
        self.click(self.CHECKOUT_BUTTON)

    def is_billing_address_displayed(self):
        return self.is_element_shown(self.BILLING_ADDRESS_HEADER)

    @allure.step("Select new billing address")
    def select_billing_new_address(self, address):
        address_select = Select(
            self.driver.find_element(*self.SELECT_BILLING_NEW_ADDRESS)
        )
        address_select.select_by_visible_text(address)

    @allure.step("Select billing country")
    def select_billing_country(self, country):
        country_select = Select(
            self.driver.find_element(*self.SELECT_BILLING_COUNTRY)
        )
        country_select.select_by_visible_text(country)

    @allure.step("Enter billing city")
    def fill_billing_city(self, city):
        self.fill_text_input(self.SELECT_BILLING_CITY, city)

    @allure.step("Enter billing address")
    def fill_billing_address1(self, address1):
        self.fill_text_input(self.SELECT_BILLING_ADDRESS1, address1)

    @allure.step("Enter postal code")
    def fill_postal_code(self, postal_code):
        self.fill_text_input(self.SELECT_BILLING_POSTAL_CODE, postal_code)

    @allure.step("Enter phone number")
    def fill_phone_number(self, phone_number):
        self.fill_text_input(self.SELECT_BILLING_PHONE_NUMBER, phone_number)

    @allure.step("Confirm billing address")
    def click_billing_button_continue(self):
        logger.info("Confirming billing address")
        self.click(self.BILLING_BUTTON_CONTINUE)

    @allure.step("Confirm shipping address")
    def click_shipping_address_button(self):
        self.click(self.SHIPPING_ADDRESS_BUTTON)

    @allure.step("Choose ground shipping")
    def choose_shipping_method_ground(self):
        self.click(self.CHOOSE_SHIPPING_METHOD_GROUND)

    @allure.step("Continue with shipping method")
    def click_shipping_method_button(self):
        logger.info("Confirming shipping method")
        self.click(self.SHIPPING_METHOD_BUTTON)

    @allure.step("Choose cash on delivery")
    def choose_payment_cash_on_delivery(self):
        self.click(self.PAYMENT_CASH_ON_DELIVERY)

    @allure.step("Continue with payment method")
    def click_payment_method_button(self):
        self.click(self.PAYMENT_METHOD_BUTTON_CONTINUE)

    def is_payment_method_displayed(self):
        return self.is_element_shown(self.PAYMENT_METHOD_HEADER)

    def is_payment_info_displayed(self) -> bool:
        return self.is_element_shown(self.PAYMENT_INFO_HEADER)

    def is_confirm_order_displayed(self) -> bool:  # ДОБАВЛЕНО
        return self.is_element_shown(self.CONFIRM_ORDER_BUTTON)

    @allure.step("Continue with payment information")
    def click_payment_info_button(self):
        self.click(self.PAYMENT_INFO_BUTTON_CONTINUE)

    @allure.step("Confirm order")
    def click_confirm_order(self):
        logger.info("Confirming order")
        self.click(self.CONFIRM_ORDER_BUTTON)


    def get_order_completed_message(self):
        return self.get_element_text(self.ORDER_COMPLETED_MESSAGE)

    # def wait_for_next_step(self):
    #     WebDriverWait(self.driver, 15).until(
    #         lambda driver: "Loading next step..." not in
    #         driver.find_element(By.TAG_NAME, "body").text)