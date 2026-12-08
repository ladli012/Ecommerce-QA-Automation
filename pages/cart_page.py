from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    cart_items = (By.CLASS_NAME, "cart_item")
    checkout_button = (By.ID, "checkout")
    continue_shopping_button = (By.ID, "continue-shopping")

    # Actions
    def get_cart_items_count(self):
        items = self.wait.until(
            EC.presence_of_all_elements_located(self.cart_items)
        )
        return len(items)

    def get_cart_item_text(self):
        item = self.wait.until(
            EC.visibility_of_element_located(self.cart_items)
        )
        return item.text

    def click_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.checkout_button)
        ).click()

    def continue_shopping(self):
        self.wait.until(
            EC.element_to_be_clickable(self.continue_shopping_button)
        ).click()



    def is_cart_empty(self):
        return len(self.driver.find_elements(*self.cart_items)) == 0


    
    def remove_cart_item(self, product_id):

        remove_button = (By.ID, f"remove-{product_id}")

        for attempt in range(3):
            try:
                button = self.wait.until(
                    EC.element_to_be_clickable(remove_button)
                )
                button.click()

                self.wait.until(
                    EC.invisibility_of_element_located(self.cart_items)
                )
                return

            except StaleElementReferenceException:
                if attempt == 2:
                    raise
