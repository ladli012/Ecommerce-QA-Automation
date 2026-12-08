
import allure

from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utilities.config import (
    PRODUCT_ID,
    FIRST_NAME,
    LAST_NAME,
    POSTAL_CODE
)


def open_checkout(logged_in_driver):

    products = ProductsPage(logged_in_driver)

    with allure.step("Add product to cart"):
        products.add_product_to_cart(PRODUCT_ID)

    with allure.step("Open shopping cart"):
        products.open_cart()

    cart = CartPage(logged_in_driver)

    with allure.step("Click checkout button"):
        cart.click_checkout()

    with allure.step("Wait for checkout information form"):
        WebDriverWait(logged_in_driver, 10).until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        )

    return CheckoutPage(logged_in_driver)


@allure.feature("Checkout")
@allure.story("Successful Checkout")
@allure.title("Verify complete checkout with valid details")
def test_complete_checkout(logged_in_driver):

    checkout = open_checkout(logged_in_driver)

    with allure.step("Enter customer details"):
        checkout.enter_first_name(FIRST_NAME)
        checkout.enter_last_name(LAST_NAME)
        checkout.enter_postal_code(POSTAL_CODE)

    with allure.step("Continue to checkout overview"):
        checkout.click_continue()

    with allure.step("Finish the order"):
        checkout.click_finish()

    with allure.step("Verify order confirmation message"):
        assert checkout.get_confirmation_message() == "Thank you for your order!"


@allure.feature("Checkout")
@allure.story("Required Field Validation")
@allure.title("Verify checkout validation for empty first name")
def test_checkout_empty_first_name(logged_in_driver):

    checkout = open_checkout(logged_in_driver)

    with allure.step("Leave first name empty and enter other details"):
        checkout.enter_last_name(LAST_NAME)
        checkout.enter_postal_code(POSTAL_CODE)

    with allure.step("Continue to checkout overview"):
        checkout.click_continue()

    with allure.step("Verify first name validation message"):
        assert "First Name is required" in checkout.get_error_message()


@allure.feature("Checkout")
@allure.story("Required Field Validation")
@allure.title("Verify checkout validation for empty last name")
def test_checkout_empty_last_name(logged_in_driver):

    checkout = open_checkout(logged_in_driver)

    with allure.step("Enter first name and postal code"):
        checkout.enter_first_name(FIRST_NAME)
        checkout.enter_postal_code(POSTAL_CODE)

    with allure.step("Continue to checkout overview"):
        checkout.click_continue()

    with allure.step("Verify last name validation message"):
        assert "Last Name is required" in checkout.get_error_message()


@allure.feature("Checkout")
@allure.story("Required Field Validation")
@allure.title("Verify checkout validation for empty postal code")
def test_checkout_empty_postal_code(logged_in_driver):

    checkout = open_checkout(logged_in_driver)

    with allure.step("Enter first name and last name"):
        checkout.enter_first_name(FIRST_NAME)
        checkout.enter_last_name(LAST_NAME)

    with allure.step("Continue to checkout overview"):
        checkout.click_continue()

    with allure.step("Verify postal code validation message"):
        assert "Postal Code is required" in checkout.get_error_message()
