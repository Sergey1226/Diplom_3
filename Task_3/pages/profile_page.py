from .base_page import BasePage
from locators.profile_locators import ProfileLocators
from helpers.urls import WebUrls


class ProfilePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = WebUrls.PROFILE_URL
    
    def open(self):
        self.open_url(self.url)
        return self
    
    def click_profile_link(self):
        self.click_with_modal_handling(ProfileLocators.PROFILE_LINK)
    
    def click_order_history_link(self):

        self.close_modal_if_present()
        self.click(ProfileLocators.ORDER_HISTORY_LINK)
    
    def click_logout_button(self):
        self.click_with_modal_handling(ProfileLocators.LOGOUT_BUTTON)
    
    def get_order_numbers_from_history(self):

        order_elements = self.find_elements(ProfileLocators.ORDER_NUMBERS_HISTORY)
        return [element.text.strip() for element in order_elements]
    
    def get_valid_order_numbers(self):

        all_orders = self.get_order_numbers_from_history()
        return [order for order in all_orders if order.startswith('#')]
    
    def is_current_page(self):
        return self.is_current_url(WebUrls.PROFILE_URL)
    
    def is_order_history_page(self):
        return self.is_current_url(WebUrls.ORDER_HISTORY_URL)
    
    def wait_for_profile_page(self):

        self.wait_for_url(WebUrls.PROFILE_URL)
    
    def wait_for_order_history_page(self):

        self.wait_for_url(WebUrls.ORDER_HISTORY_URL)
    
    def wait_for_logout_success(self):

        self.wait_for_url(WebUrls.LOGIN_URL)

    def go_to_order_history(self):

        self.wait_for_profile_page()
        self.click_order_history_link()
        self.wait_for_order_history_page()
        
    def get_recent_orders(self, count=5):

        all_orders = self.get_valid_order_numbers()
        return all_orders[:count] if all_orders else []