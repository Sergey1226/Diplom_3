import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from helpers.api_client import ApiClient
from helpers.data import TestUserData, RealUserData
from pages.main_page import MainPage
from pages.login_page import LoginPage


class WebDriverFactory:
    @staticmethod
    def create_driver(browser_name):
        if browser_name == "chrome":
            options = ChromeOptions()
            options.add_argument("--window-size=1920,1080")
            return webdriver.Chrome(options=options)
        elif browser_name == "firefox":
            return webdriver.Firefox()
        else:
            raise ValueError(f"Unsupported browser: {browser_name}")

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", 
                     help="Browser to run tests: chrome or firefox")

@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser")
    driver = WebDriverFactory.create_driver(browser_name)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def registered_user():

    api_client = ApiClient()
    
    email = TestUserData.generate_email()
    password = TestUserData.PASSWORD
    name = TestUserData.NAME
    
    response_data = api_client.create_user(email, password, name)
    
    if "accessToken" in response_data:
        user_data = {
            "email": email,
            "password": password,
            "name": name,
            "access_token": response_data["accessToken"]
        }
        yield user_data
        api_client.delete_user(user_data["access_token"])
    else:
        raise Exception(f"Failed to create user: {response_data}")

@pytest.fixture(scope="function")
def logged_in_main_page(driver, registered_user):

    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    
    main_page.open()
    main_page.click_personal_account()
    login_page.login(registered_user["email"], registered_user["password"])
    
    main_page.wait_for_page_loaded()
    return main_page

@pytest.fixture(scope="function")
def real_user_logged_in(driver):

    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    
    main_page.open()
    main_page.click_personal_account()
    login_page.login(RealUserData.EMAIL, RealUserData.PASSWORD)
    
    main_page.wait_for_page_loaded()
    return main_page

@pytest.fixture(scope="function")
def authenticated_user(driver, registered_user):

    main_page = MainPage(driver)
    login_page = LoginPage(driver)
    
    main_page.open()
    main_page.click_personal_account()
    login_page.login(registered_user["email"], registered_user["password"])
    
    main_page.close_modal_if_present()
    main_page.wait_for_page_loaded()
    
    return main_page