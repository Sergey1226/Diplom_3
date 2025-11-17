from .base_page import BasePage
from locators.main_locators import MainLocators
from locators.base_locators import BaseLocators
from helpers.urls import WebUrls
import time

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = WebUrls.BASE_URL
    
    def open(self):
        self.open_url(self.url)
        return self
    
    def is_current_page(self):
        current_url = self.get_current_url().rstrip('/')
        expected_url = self.url.rstrip('/')
        return current_url == expected_url
    
    def click_personal_account(self):
        self.click_with_modal_handling(BaseLocators.PERSONAL_ACCOUNT_BUTTON)
    
    def click_constructor(self):
        self.click_with_modal_handling(BaseLocators.CONSTRUCTOR_BUTTON)
    
    def click_order_feed(self):
        self.click_with_modal_handling(BaseLocators.ORDER_FEED_BUTTON)
    
    def click_ingredient(self, index=0):
        ingredients = self.find_elements(MainLocators.INGREDIENT_ITEM)
        if index < len(ingredients):
            self.click_element(ingredients[index])
    
    def click_element(self, element):
        self.execute_script("arguments[0].click();", element)
    
    def is_ingredient_modal_visible(self):
        return self.is_visible(MainLocators.INGREDIENT_MODAL)
    
    def close_ingredient_modal(self):
        self.click(MainLocators.CLOSE_INGREDIENT_MODAL_BUTTON)
        self.wait_for_element_invisible(MainLocators.INGREDIENT_MODAL)
    
    def get_ingredient_counter(self, index=0):
        ingredients = self.find_elements(MainLocators.INGREDIENT_ITEM)
        if index < len(ingredients):
            counter_elements = self.find_elements_in_element(
                ingredients[index], MainLocators.INGREDIENT_COUNTER
            )
            if counter_elements:
                return int(counter_elements[0].text)
        return 0
    
    def add_fluorescent_bun_to_constructor(self):

        source = self.wait_for_element_visible(MainLocators.FLUORESCENT_BUN)
        target = self.wait_for_element_visible(MainLocators.CONSTRUCTOR_AREA)
        self.drag_and_drop_js(source, target)
        self.wait_for_element_visible(MainLocators.FLUORESCENT_BUN_COUNTER)
    
    def drag_and_drop_js(self, source, target):
        self.execute_script("""
            var source = arguments[0];
            var target = arguments[1];
            var dragEvent = new DragEvent('dragstart', { bubbles: true });
            source.dispatchEvent(dragEvent);
            var dropEvent = new DragEvent('drop', { bubbles: true });
            target.dispatchEvent(dropEvent);
        """, source, target)
    
    def get_fluorescent_bun_counter(self):
        try:
            counter_element = self.find_element(MainLocators.FLUORESCENT_BUN_COUNTER)
            return int(counter_element.text)
        except:
            return 0
    
    def click_order_button(self):

        self.close_modal_if_present()
        
        self.wait_for_element_clickable(MainLocators.ORDER_BUTTON)
        self.click(MainLocators.ORDER_BUTTON)
    
    def is_order_modal_visible(self):
        return self.is_visible(MainLocators.ORDER_NUMBER_MODAL)
    
    def get_order_number_from_modal(self):
        
        for _ in range(10):
            order_text = self.get_text(MainLocators.ORDER_NUMBER_MODAL)
            if order_text and order_text != '9999':
                return order_text
            time.sleep(1)
        
        return None
    
    def close_order_modal(self):
        self.click_with_modal_handling(MainLocators.MODAL_ORDER_CLOSE_BUTTON)
        self.wait_for_element_invisible(MainLocators.ORDER_NUMBER_MODAL)

    def wait_for_ingredients_loaded(self):

        return self.wait_for_element_visible(MainLocators.BUNS_SECTION)
    
    def create_simple_order(self):

        self.open()
        self.wait_for_page_loaded()
        
        self.wait_for_element_visible(MainLocators.BUNS_SECTION)
        
        self.add_fluorescent_bun_to_constructor()
        
        bun_counter = self.get_fluorescent_bun_counter()
        if bun_counter == 0:

            self.add_fluorescent_bun_to_constructor()
            bun_counter = self.get_fluorescent_bun_counter()
        

        assert bun_counter > 0, "Ингредиент не был добавлен в конструктор"
        

        self.click_order_button()
        

        self.wait_for_element_visible(MainLocators.ORDER_NUMBER_MODAL)
        
        return self.get_order_number_from_modal()

    def click_first_order(self):

        self.click_order(0)