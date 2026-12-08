
import allure

from utilities.config import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage


@allure.feature("Login")
@allure.story("Valid Login")
@allure.title("Verify login with valid credentials")
@allure.description("Verify that a user can successfully log in using valid credentials.")
def test_valid_login(driver):

    with allure.step("Open SauceDemo login page"):
        driver.get(BASE_URL)

    login = LoginPage(driver)

    with allure.step("Enter valid username and password"):
        login.enter_username(USERNAME)
        login.enter_password(PASSWORD)

    with allure.step("Click login button"):
        login.click_login()

    with allure.step("Verify successful login"):
        assert "inventory" in driver.current_url


@allure.feature("Login")
@allure.story("Invalid Login")
@allure.title("Verify login with invalid credentials")
def test_invalid_login(driver):

    driver.get(BASE_URL)
    login = LoginPage(driver)

    with allure.step("Enter invalid username and password"):
        login.enter_username("invalid_user")
        login.enter_password(PASSWORD)

    with allure.step("Click login button"):
        login.click_login()

    with allure.step("Verify error message"):
        error = login.get_error_message()
        assert "do not match" in error


@allure.feature("Login")
@allure.story("Empty Credentials")
@allure.title("Verify login with empty username")
def test_empty_username(driver):

    driver.get(BASE_URL)
    login = LoginPage(driver)

    with allure.step("Leave username empty and enter password"):
        login.enter_password(PASSWORD)

    with allure.step("Click login button"):
        login.click_login()

    with allure.step("Verify username required error"):
        error = login.get_error_message()
        assert "Username is required" in error


@allure.feature("Login")
@allure.story("Empty Credentials")
@allure.title("Verify login with empty password")
def test_empty_password(driver):

    driver.get(BASE_URL)
    login = LoginPage(driver)

    with allure.step("Enter username and leave password empty"):
        login.enter_username(USERNAME)

    with allure.step("Click login button"):
        login.click_login()

    with allure.step("Verify password required error"):
        error = login.get_error_message()
        assert "Password is required" in error


@allure.feature("Login")
@allure.story("Locked Out User")
@allure.title("Verify login with locked out user")
def test_locked_out_user(driver):

    driver.get(BASE_URL)
    login = LoginPage(driver)

    with allure.step("Enter locked out user credentials"):
        login.enter_username("locked_out_user")
        login.enter_password(PASSWORD)

    with allure.step("Click login button"):
        login.click_login()

    with allure.step("Verify locked out error message"):
        error = login.get_error_message()
        assert "locked out" in error.lower()
