from selenium.webdriver.common.by import By


class LoginPageLocators:
    
    # ОСНОВНЫЕ ПОЛЯ ФОРМЫ
    EMAIL_INPUT = (By.XPATH, '//input[@name="name"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@type="password"]')
    LOGIN_BUTTON = (By.XPATH, '//button[text()="Войти"]')
    
    # ССЫЛКИ ДЛЯ ПЕРЕХОДА
    REGISTER_LINK = (By.XPATH, '//a[text()="Зарегистрироваться"]')
    FORGOT_PASSWORD_LINK = (By.XPATH, '//a[text()="Восстановить пароль"]')