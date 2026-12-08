
import allure

from pages.products_page import ProductsPage
from utilities.config import PRODUCT_ID


@allure.feature("Products")
@allure.story("Add Product to Cart")
@allure.title("Verify product can be added to cart")
@allure.description("Verify that a user can add a product to the shopping cart.")
def test_add_product_to_cart(logged_in_driver):

    products = ProductsPage(logged_in_driver)

    with allure.step("Verify products page is displayed"):
        assert products.get_page_title() == "Products"

    with allure.step("Add product to cart"):
        products.add_product_to_cart(PRODUCT_ID)

    with allure.step("Verify cart count is updated"):
        assert products.get_cart_count() == "1"


@allure.feature("Products")
@allure.story("Product Listing")
@allure.title("Verify all products are displayed")
def test_verify_all_products_displayed(logged_in_driver):

    products = ProductsPage(logged_in_driver)

    with allure.step("Retrieve all displayed products"):
        all_products = products.get_all_products()

    with allure.step("Verify all six products are displayed"):
        assert len(all_products) == 6


@allure.feature("Products")
@allure.story("Product Sorting")
@allure.title("Verify products can be sorted by price low to high")
def test_sort_products_low_to_high(logged_in_driver):

    products = ProductsPage(logged_in_driver)

    with allure.step("Sort products by price from low to high"):
        products.sort_products_low_to_high()

    with allure.step("Retrieve product prices"):
        prices = products.get_product_prices()

    with allure.step("Verify prices are in ascending order"):
        assert prices == sorted(prices)
