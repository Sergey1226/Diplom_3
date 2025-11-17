import pytest
import allure
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage
from locators.main_locators import MainLocators

@allure.feature("Основной функционал")
class TestMainFunctionality:
            
    @allure.title("Переход по клику на 'Конструктор'")
    def test_go_to_constructor(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        
        order_feed_page.open()
        order_feed_page.wait_for_page_loaded()
        assert order_feed_page.is_current_page()
        
        main_page.click_constructor()
        main_page.wait_for_page_loaded()
        

        assert main_page.is_current_page()

    @allure.title("Переход по клику на 'Лента заказов'")
    def test_go_to_order_feed(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        
        main_page.open()
        main_page.wait_for_page_loaded()
        main_page.click_order_feed()
        
        order_feed_page.wait_for_page_loaded()
        assert order_feed_page.is_current_page()

    @allure.title("Клик на ингредиент открывает всплывающее окно с деталями")
    def test_ingredient_click_opens_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_for_page_loaded()
        
        main_page.click_ingredient(0)
        assert main_page.is_ingredient_modal_visible()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_for_page_loaded()
        
        main_page.click_ingredient(0)
        assert main_page.is_ingredient_modal_visible()
        
        main_page.close_ingredient_modal()
        assert not main_page.is_ingredient_modal_visible()

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_for_page_loaded()
    
        initial_counter = main_page.get_fluorescent_bun_counter()
        main_page.add_fluorescent_bun_to_constructor()
        new_counter = main_page.get_fluorescent_bun_counter()
        
        assert new_counter > initial_counter

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_in_user_can_create_order(self, logged_in_main_page):
        main_page = logged_in_main_page
        

        main_page.add_fluorescent_bun_to_constructor()
        assert main_page.get_fluorescent_bun_counter() > 0
        
        main_page.click_order_button()
        
        main_page.wait_for_element_visible(MainLocators.ORDER_NUMBER_MODAL)
        assert main_page.is_order_modal_visible()