import logging
import allure
from faker import Faker
from pages.shopping_page import ShoppingPage
from pages.login_page import LoginPage

logger = logging.getLogger(__name__)
fake = Faker()

@allure.title("Successful product purchase")
@allure.description("User successfully completes the purchase process")
@allure.feature("SHOPPING")
@allure.story("Successful purchase")
def test_adding_success(driver):
    logger.info("Starting successful purchase test")

    login_page = LoginPage(driver)    # Авторизация
    login_page.open_login_page()
    login_page.log_in("manuel11@gmail.com", "Manuel12345$")

    shopping_page = ShoppingPage(driver)    # Добавление товара в корзину
    shopping_page.click_page_button()
    shopping_page.click_add_to_cart()
    shopping_page.open_shop_cart()

    shopping_page.set_quantity(1)    # Устанавливаем количество товара
    shopping_page.click_update_cart()

    assert shopping_page.get_quantity() == "1", \
        "Product quantity in cart is incorrect"    # проверяет количество товара в корзине

    shopping_page.fill_check_box()    # Переход к оформлению заказа
    shopping_page.checkout_button()

    assert shopping_page.is_page_redirected("/onepagecheckout"), \
        "Checkout page was not opened"
    assert shopping_page.is_billing_address_displayed(), \
        "Billing address section is not displayed"

    shopping_page.select_billing_new_address("New Address")    # Заполнение Billing Address
    shopping_page.select_billing_country("Israel")
    shopping_page.fill_billing_city("Haifa")
    shopping_page.fill_billing_address1("Ben Gurion 1")
    shopping_page.fill_postal_code("1234567")
    shopping_page.fill_phone_number("0531112233")

    # city = fake.city()
    # address = fake.street_address()
    # postal_code = fake.numerify("#######")
    # phone = fake.numerify(text="050########")
    #
    # shopping_page.select_billing_new_address("New Address")
    # shopping_page.select_billing_country("Israel")
    # shopping_page.fill_billing_city(city)
    # shopping_page.fill_billing_address1(address)
    # shopping_page.fill_postal_code(postal_code)
    # shopping_page.fill_phone_number(phone)


    shopping_page.click_billing_button_continue()

    shopping_page.click_shipping_address_button()    # Подтверждение Shipping Address

    shopping_page.choose_shipping_method_ground()    # Выбор способа доставки
    shopping_page.click_shipping_method_button()

    # shopping_page.wait_for_next_step()

    assert shopping_page.is_payment_method_displayed(), \
        "Payment method section is not displayed"

    shopping_page.choose_payment_cash_on_delivery()    # Выбор способа оплаты Cash On Delivery
    shopping_page.click_payment_method_button()

    # shopping_page.wait_for_next_step()

    assert shopping_page.is_payment_info_displayed(), \
        "Payment information section is not displayed"

    shopping_page.click_payment_info_button()    # Переход к Payment Information

    # shopping_page.wait_for_next_step()

    assert shopping_page.is_confirm_order_displayed(), \
        "Confirm order button is not displayed"

    shopping_page.click_confirm_order()    # Подтверждение заказа

    assert shopping_page.get_order_completed_message() == (
        "Your order has been successfully processed!"), "Order was not completed successfully"

    logger.info("Purchase completed successfully")
