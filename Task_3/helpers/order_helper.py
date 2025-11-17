from locators.main_locators import MainLocators

class OrderHelper:
    def __init__(self, main_page):
        self.main_page = main_page
    
    def create_simple_order(self):
        self.main_page.open()
        self.main_page.wait_for_page_loaded()
        
        self.main_page.wait_for_ingredients_loaded()
        
        self.main_page.add_fluorescent_bun_to_constructor()
        
        bun_counter = self.main_page.get_fluorescent_bun_counter()
        assert bun_counter > 0, "Ингредиент не был добавлен в конструктор"
        
        self.main_page.click_order_button()
        
        self.main_page.wait_for_element_visible(MainLocators.ORDER_NUMBER_MODAL)
        return self.main_page.get_order_number_from_modal()
    
    def get_initial_order_counters(self):
        from pages.order_feed_page import OrderFeedPage
        order_feed_page = OrderFeedPage(self.main_page.driver)
        order_feed_page.open()
        order_feed_page.wait_for_page_loaded()
        
        initial_total = order_feed_page.get_total_orders_count()
        initial_today = order_feed_page.get_today_orders_count()
        
        return {
            "initial_total": initial_total,
            "initial_today": initial_today
        }