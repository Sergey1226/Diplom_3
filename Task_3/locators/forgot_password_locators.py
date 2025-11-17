from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:
    
    # ПОЛЯ ФОРМЫ ВОССТАНОВЛЕНИЯ
    EMAIL_INPUT = (By.XPATH, '//input[@name="name"]')
    RECOVER_BUTTON = (By.XPATH, '//button[text()="Восстановить"]')
    
    SHOW_HIDE_PASSWORD_BUTTON = (By.XPATH, '//div[contains(@class, "input__icon")]')
    PASSWORD_FIELD_VISIBLE = (By.XPATH, '//input[@type="text" and @name="Введите новый пароль"]')
    PASSWORD_FIELD_HIDDEN = (By.XPATH, '//input[@type="password" and @name="Введите новый пароль"]')