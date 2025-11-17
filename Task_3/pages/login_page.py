from .base_page import BasePage
from locators.login_locators import LoginPageLocators  
from helpers.urls import WebUrls


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = WebUrls.LOGIN_URL
    
    def open(self):
        self.driver.get(self.url)
    
    def enter_email(self, email):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)  
    
    def enter_password(self, password):
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)  
    
    def click_login_button(self):
        self.click_with_modal_handling(LoginPageLocators.LOGIN_BUTTON)  
    
    def click_forgot_password_link(self):
        self.click_with_modal_handling(LoginPageLocators.FORGOT_PASSWORD_LINK)  
    
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
        self.wait_for_url_contains("/")
    
    def wait_for_login_success(self):
        self.wait_for_url_contains("/")
        
    def is_current_page(self):
        return self.get_current_url() == WebUrls.LOGIN_URL
