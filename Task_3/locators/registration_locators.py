from selenium.webdriver.common.by import By


class RegistrationPageLocators:
    
    # ПОЛЯ ФОРМЫ РЕГИСТРАЦИИ
    NAME_INPUT = (By.XPATH, '//input[@name="name"]')
    EMAIL_INPUT = (By.XPATH, '//input[@name="name"]')
    PASSWORD_INPUT = (By.XPATH, '//input[@type="password"]')
    REGISTER_BUTTON = (By.XPATH, '//button[text()="Зарегистрироваться"]')