from selenium.webdriver.common.by import By


class OrderLocators:
    # Лента заказов
    ORDER_NUMBERS_LENTA = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__OLh59')]//li[contains(@class, 'OrderHistory_listItem__2x95r')][1]")
    
    ORDER_MODAL = (By.XPATH, '//div[contains(@class, "Modal_orderBox__1xWdi")]')

    # Счетчики
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    
    # Статус "В работе"
    ORDERS_IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__1YFem')]//li")
    
    # Номера заказов в ленте
    ORDER_NUMBERS_FEED = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__OLh59')]//p[contains(@class, 'text_type_digits-default')]")