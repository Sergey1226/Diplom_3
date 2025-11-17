from .base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordPageLocators 
from helpers.urls import WebUrls


class ForgotPasswordPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = WebUrls.FORGOT_PASSWORD_URL
    
    def open(self):
        self.open_url(self.url)
    
    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)  
    
    def click_recover_button(self):
        self.click_with_modal_handling(ForgotPasswordPageLocators.RECOVER_BUTTON)  
    
    def click_show_hide_password_button(self):
        self.click_with_modal_handling(ForgotPasswordPageLocators.SHOW_HIDE_PASSWORD_BUTTON)  
    
    def is_password_field_active(self):
        return self.is_visible(ForgotPasswordPageLocators.PASSWORD_FIELD_VISIBLE)  
    
    def is_current_page(self):
        return self.is_current_url(WebUrls.FORGOT_PASSWORD_URL)