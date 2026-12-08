
from selenium.webdriver.common.by import By


class ProductsPage:

    def __init__(self, driver):
        self.driver = driver

    # Locators
    page_title = (By.CLASS_NAME, "title")
    shopping_cart = (By.CLASS_NAME, "shopping_cart_link")
    cart_badge = (By.CLASS_NAME, "shopping_cart_badge")

    # Actions
    def get_page_title(self):
        return self.driver.find_element(*self.page_title).text

    def add_product_to_cart(self, product_id):
        locator = (By.ID, f"add-to-cart-{product_id}")
        self.driver.find_element(*locator).click()

    def get_cart_count(self):
        return self.driver.find_element(*self.cart_badge).text

    def open_cart(self):
        self.driver.find_element(*self.shopping_cart).click()


    def get_all_products(self):
        return self.driver.find_elements(By.CLASS_NAME, "inventory_item")

    def sort_products_low_to_high(self):
        from selenium.webdriver.support.ui import Select

        sort_dropdown = self.driver.find_element(By.CLASS_NAME, "product_sort_container")
        Select(sort_dropdown).select_by_value("lohi")

    def get_product_prices(self):
        price_elements = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        return [float(price.text.replace("$", "")) for price in price_elements]
