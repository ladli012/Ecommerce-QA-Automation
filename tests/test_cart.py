
import allure

from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from utilities.config import PRODUCT_ID


@allure.feature("Cart")
@allure.story("Cart Item Verification")
@allure.title("Verify added product appears in cart")
def test_verify_cart_item(logged_in_driver):

    products = ProductsPage(logged_in_driver)

    with allure.step("Add product to cart"):
        products.add_product_to_cart(PRODUCT_ID)

    with allure.step("Open shopping cart"):
        products.open_cart()

    cart = CartPage(logged_in_driver)

    with allure.step("Verify cart contains one item"):
        assert cart.get_cart_items_count() == 1

    with allure.step("Verify correct product is displayed"):
        assert "Sauce Labs Backpack" in cart.get_cart_item_text()


@allure.feature("Cart")
@allure.story("Empty Cart")
@allure.title("Verify shopping cart is empty")
def test_verify_empty_cart(logged_in_driver):

    products = ProductsPage(logged_in_driver)

    with allure.step("Open shopping cart"):
        products.open_cart()

    cart = CartPage(logged_in_driver)

    with allure.step("Verify cart has no products"):
        assert cart.is_cart_empty()


@allure.feature("Cart")
@allure.story("Remove Product")
@allure.title("Verify product can be removed from cart")
def test_remove_product_from_cart(logged_in_driver):

    products = ProductsPage(logged_in_driver)

    with allure.step("Add product to cart"):
        products.add_product_to_cart(PRODUCT_ID)

    with allure.step("Open shopping cart"):
        products.open_cart()

    cart = CartPage(logged_in_driver)

    with allure.step("Remove product from cart"):
        cart.remove_cart_item(PRODUCT_ID)

    with allure.step("Verify cart is empty"):
        assert cart.is_cart_empty()




    