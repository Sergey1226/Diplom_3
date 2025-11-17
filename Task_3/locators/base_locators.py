from selenium.webdriver.common.by import By

class BaseLocators:
    # ХЕДЕР - общий для всех страниц
    CONSTRUCTOR_BUTTON = (By.XPATH, '//p[text()="Конструктор"]')
    ORDER_FEED_BUTTON = (By.XPATH, '//p[text()="Лента Заказов"]')
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, '//a[@href="/account"]')
    
    # ЛОГОТИП
    HEADER_LOGO = (By.XPATH, '//div[contains(@class, "AppHeader_header__logo")]')
    
    # МОДАЛЬНЫЕ ОКНА - ВСЕ ВАРИАНТЫ
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")
    MODAL_OVERLAY_ALT1 = (By.XPATH, "//div[contains(@class, 'modal_overlay')]")
    MODAL_OVERLAY_ALT2 = (By.XPATH, "//div[contains(@class, 'Modal_overlay')]")
    
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    MODAL_CLOSE_BUTTON_ALT1 = (By.XPATH, "//button[contains(@class, 'modal__close')]")
    MODAL_CLOSE_BUTTON_ALT2 = (By.XPATH, "//button[contains(@class, 'close')]")
    
    # Активные состояния
    CONSTRUCTOR_BUTTON_ACTIVE = (By.XPATH, '//p[text()="Конструктор" and contains(@class, "active")]')
    ORDER_FEED_BUTTON_ACTIVE = (By.XPATH, '//p[text()="Лента Заказов" and contains(@class, "active")]')