import pytest
import allure
from pages.profile_page import ProfilePage
from pages.login_page import LoginPage


@allure.feature("Личный кабинет")
class TestUserProfile:

    @allure.title("Переход по клику на 'Личный кабинет'")
    def test_go_to_personal_account(self, logged_in_main_page):
        logged_in_main_page.click_personal_account()
        
        profile_page = ProfilePage(logged_in_main_page.driver)
        profile_page.wait_for_profile_page()
        assert profile_page.is_current_page()

    @allure.title("Переход в раздел 'История заказов'")
    def test_go_to_order_history(self, logged_in_main_page):
        logged_in_main_page.click_personal_account()
        
        profile_page = ProfilePage(logged_in_main_page.driver)
        profile_page.wait_for_profile_page()
        profile_page.close_modal_if_present()
        profile_page.click_order_history_link()
        profile_page.wait_for_order_history_page()
        assert profile_page.is_order_history_page()

    @allure.title("Выход из аккаунта")
    def test_logout_from_account(self, logged_in_main_page):
        logged_in_main_page.click_personal_account()
        
        profile_page = ProfilePage(logged_in_main_page.driver)
        profile_page.wait_for_profile_page()
        profile_page.close_modal_if_present()
        profile_page.click_logout_button()
        profile_page.wait_for_logout_success()
        
        login_page = LoginPage(logged_in_main_page.driver)
        assert login_page.is_current_page()

