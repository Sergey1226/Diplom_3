from selenium.webdriver.common.by import By


class ProfileLocators:
    # Профиль
    PROFILE_LINK = (By.XPATH, '//a[text()="Профиль"]')
    ORDER_HISTORY_LINK = (By.XPATH, '//a[text()="История заказов"]')
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]")
    
    ORDER_NUMBERS_HISTORY = (By.XPATH, "//ul[contains(@class, 'OrderHistory_profileList__374GU')]//p[contains(@class, 'text_type_digits-default')]")