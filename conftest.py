

# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.by import By

# from utilities.config import (
#     BROWSER,
#     BASE_URL,
#     USERNAME,
#     PASSWORD
# )

# from pages.login_page import LoginPage


# @pytest.fixture
# def driver():

#     if BROWSER.lower() == "chrome":

#         driver_path = Path(__file__).parent / "drivers" / "chromedriver.exe"

#         service = Service(executable_path=str(driver_path))

#         browser = webdriver.Chrome(service=service)

#     else:
#         raise ValueError("Unsupported browser")

#     browser.maximize_window()

#     yield browser

#     browser.quit()


# @pytest.fixture
# def logged_in_driver(driver):

#     driver.get(BASE_URL)

#     login = LoginPage(driver)

#     login.enter_username(USERNAME)
#     login.enter_password(PASSWORD)
#     login.click_login()

#     # Wait until the Products page is fully loaded
#     WebDriverWait(driver, 10).until(
#         EC.visibility_of_element_located((By.ID, "inventory_container"))
#     )

#     return driver
















































import os
import pytest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from utilities.config import (
    BROWSER,
    BASE_URL,
    USERNAME,
    PASSWORD
)

from pages.login_page import LoginPage


@pytest.fixture
def driver():

    if BROWSER.lower() == "chrome":

        options = Options()

        if os.getenv("CI") == "true":
            # GitHub Actions (Ubuntu)
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")

            browser = webdriver.Chrome(options=options)

        else:
            # Local Windows
            driver_path = Path(__file__).parent / "drivers" / "chromedriver.exe"
            service = Service(executable_path=str(driver_path))
            browser = webdriver.Chrome(
                service=service,
                options=options
            )

    else:
        raise ValueError("Unsupported browser")

    browser.maximize_window()

    yield browser

    browser.quit()


@pytest.fixture
def logged_in_driver(driver):

    driver.get(BASE_URL)

    login = LoginPage(driver)

    login.enter_username(USERNAME)
    login.enter_password(PASSWORD)
    login.click_login()

    # Wait until the Products page is fully loaded
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "inventory_container"))
    )

    return driver
