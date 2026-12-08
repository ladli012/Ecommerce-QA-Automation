
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Locators
    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")
    continue_button = (By.ID, "continue")
    finish_button = (By.ID, "finish")
    complete_header = (By.CLASS_NAME, "complete-header")
    error_message = (By.CSS_SELECTOR, "[data-test='error']")

    # Actions
    def enter_first_name(self, name):
        self.wait.until(
            EC.visibility_of_element_located(self.first_name)
        ).send_keys(name)

    def enter_last_name(self, name):
        self.wait.until(
            EC.visibility_of_element_located(self.last_name)
        ).send_keys(name)

    def enter_postal_code(self, code):
        self.wait.until(
            EC.visibility_of_element_located(self.postal_code)
        ).send_keys(code)

    def click_continue(self):
        self.wait.until(
            EC.element_to_be_clickable(self.continue_button)
        ).click()

    def click_finish(self):
        self.wait.until(
            EC.element_to_be_clickable(self.finish_button)
        ).click()

    def get_confirmation_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.complete_header)
        ).text

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.error_message)
        ).text
