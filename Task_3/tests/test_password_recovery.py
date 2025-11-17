import pytest
import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from helpers.data import TestUserData


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля со страницы логина")
    def test_go_to_password_recovery_page_from_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_forgot_password_link()
        
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.wait_for_page_loaded()
        assert forgot_password_page.is_current_page()

    @allure.title("Восстановление пароля с валидным email")
    def test_recover_password_with_valid_email(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.wait_for_page_loaded()

        test_email = TestUserData.generate_email()
        forgot_password_page.enter_email(test_email)
        forgot_password_page.click_recover_button()
        
        forgot_password_page.wait_for_url_contains("reset-password")
        assert forgot_password_page.is_current_url_contains("reset-password")

    @allure.title("Отображение пароля при клике на иконку глаза на странице сброса")
    def test_show_password_on_reset_page(self, driver):
        forgot_password_page = ForgotPasswordPage(driver)
        forgot_password_page.open()
        forgot_password_page.wait_for_page_loaded()
        
        test_email = TestUserData.generate_email()
        forgot_password_page.enter_email(test_email)
        forgot_password_page.click_recover_button()
        
        forgot_password_page.wait_for_url_contains("reset-password")
        forgot_password_page.click_show_hide_password_button()
        
        assert forgot_password_page.is_password_field_active()