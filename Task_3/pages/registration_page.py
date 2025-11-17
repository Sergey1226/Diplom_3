from .base_page import BasePage
from locators.registration_locators import RegistrationPageLocators  
from helpers.urls import WebUrls


class RegistrationPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = WebUrls.REGISTER_URL
    
    def open(self):
        self.driver.get(self.url)
    
    def register_user(self, name, email, password):
        self.send_keys(RegistrationPageLocators.NAME_INPUT, name)  
        self.send_keys(RegistrationPageLocators.EMAIL_INPUT, email)  
        self.send_keys(RegistrationPageLocators.PASSWORD_INPUT, password)  
        self.click(RegistrationPageLocators.REGISTER_BUTTON)  