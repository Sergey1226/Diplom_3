from .base_page import BasePage
from locators.order_locators import OrderLocators
from helpers.urls import WebUrls


class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = WebUrls.ORDER_FEED_URL
    
    def open(self):
        self.open_url(self.url)
    
    def click_first_order(self):

        orders = self.find_elements(OrderLocators.ORDER_NUMBERS_LENTA)
        if orders:
            self.click_with_modal_handling(orders[0])
    
    def is_order_modal_visible(self):
        return self.is_visible(OrderLocators.ORDER_MODAL)
    
    def get_total_orders_count(self):
        try:
            return int(self.get_text(OrderLocators.TOTAL_ORDERS_COUNT))
        except:
            return 0
    
    def get_today_orders_count(self):
        try:
            return int(self.get_text(OrderLocators.TODAY_ORDERS_COUNT))
        except:
            return 0
    
    def get_orders_in_progress(self):

        orders = self.find_elements(OrderLocators.ORDERS_IN_PROGRESS_LIST)
        return [order.text for order in orders if order.text]

    def is_order_in_feed(self, order_number):

        order_elements = self.find_elements(OrderLocators.ORDER_NUMBERS_FEED)
        order_texts = [order.text for order in order_elements]
        return order_number in order_texts
    
    def is_current_page(self):
        return self.is_current_url(WebUrls.ORDER_FEED_URL)
    
    def is_order_in_progress_section(self, order_number):

        orders = self.get_orders_in_progress()
        return any(str(order_number) in order_text for order_text in orders)
    
    def wait_for_order_in_progress(self, order_number):

        self.wait_for_element_visible(OrderLocators.ORDERS_IN_PROGRESS_LIST)
        
        def check_order():
            return self.is_order_in_progress_section(order_number)
        
        return self.wait_for_condition(check_order)
    
    def wait_for_any_order_in_progress(self):

        return self.wait_for_element_visible(OrderLocators.ORDERS_IN_PROGRESS_LIST)
    
    def find_order_in_feed_by_various_formats(self, order_number):

        clean_order_number = order_number.replace('#', '').strip()
        
        test_numbers = [
            clean_order_number,                    
            clean_order_number.lstrip('0'),        
            f"#{clean_order_number}",               
            f"#{clean_order_number.lstrip('0')}"   
        ]
        
        for test_num in test_numbers:
            if self.is_order_in_feed(test_num):
                return True
        return False

    def find_any_order_from_list(self, order_numbers):

        for order_number in order_numbers:
            if self.find_order_in_feed_by_various_formats(order_number):
                return True
        return False