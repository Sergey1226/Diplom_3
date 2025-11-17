import pytest
import allure
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage
from pages.main_page import MainPage
from helpers.order_helper import OrderHelper  


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает всплывающее окно с деталями")
    def test_order_click_opens_modal(self, driver):
        order_feed_page = OrderFeedPage(driver)
        order_feed_page.open()
        
        order_feed_page.click_first_order()
        assert order_feed_page.is_order_modal_visible()

    @allure.title("Заказы пользователя из истории отображаются в ленте заказов")
    def test_user_orders_in_order_feed(self, real_user_logged_in):
        profile_page = ProfilePage(real_user_logged_in.driver)
        order_feed_page = OrderFeedPage(real_user_logged_in.driver)

        real_user_logged_in.click_personal_account()
        profile_page.go_to_order_history()

        recent_orders = profile_page.get_recent_orders(5)
        assert len(recent_orders) > 0, "В истории заказов нет заказов"

        order_feed_page.open()

        found = order_feed_page.find_any_order_from_list(recent_orders)
        
        assert found, (
            f"Ни один из последних заказов из истории не найден в ленте. "
            f"Последние заказы в истории: {recent_orders}"
        )

    @allure.title("При создании нового заказа счётчик 'Выполнено за всё время' увеличивается")
    def test_total_orders_counter_increases(self, authenticated_user):

        order_helper = OrderHelper(authenticated_user)
        order_feed_page = OrderFeedPage(authenticated_user.driver)
        
        counters_before = order_helper.get_initial_order_counters()
        
        order_number = order_helper.create_simple_order()
        assert order_number is not None, "Заказ не был создан"
        
        order_feed_page.open()
        new_total = order_feed_page.get_total_orders_count()
        
        assert new_total > counters_before["initial_total"]

    @allure.title("При создании нового заказа счётчик 'Выполнено за сегодня' увеличивается")
    def test_today_orders_counter_increases(self, authenticated_user):

        order_helper = OrderHelper(authenticated_user)
        order_feed_page = OrderFeedPage(authenticated_user.driver)
        

        counters_before = order_helper.get_initial_order_counters()
        

        order_number = order_helper.create_simple_order()
        assert order_number is not None, "Заказ не был создан"
        

        order_feed_page.open()
        new_today = order_feed_page.get_today_orders_count()
        
        assert new_today > counters_before["initial_today"]

    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_number_in_progress_section(self, authenticated_user):

        order_helper = OrderHelper(authenticated_user)
        order_feed_page = OrderFeedPage(authenticated_user.driver)
        

        order_number = order_helper.create_simple_order()
        assert order_number is not None, "Заказ не был создан"
        

        order_feed_page.open()
        assert order_feed_page.wait_for_order_in_progress(order_number)