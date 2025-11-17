from selenium.webdriver.common.by import By

class MainLocators:
    # КОНСТРУКТОР - разделы
    BUNS_SECTION = (By.XPATH, '//span[text()="Булки"]')
    SAUCES_SECTION = (By.XPATH, '//span[text()="Соусы"]')
    FILLINGS_SECTION = (By.XPATH, '//span[text()="Начинки"]')
    
    # ИНГРЕДИЕНТЫ - общие локаторы
    INGREDIENT_ITEM = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient__1TVf6')]")
    INGREDIENT_COUNTER = (By.XPATH, ".//p[contains(@class, 'counter_counter__num__3nue1')]")
    
    # ФЛЮОРЕСЦЕНТНАЯ БУЛКА - для создания заказа
    FLUORESCENT_BUN = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']/ancestor::a[contains(@class, 'BurgerIngredient_ingredient')]")
    FLUORESCENT_BUN_COUNTER = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']/ancestor::a//p[contains(@class, 'counter_counter__num__3nue1')]")
    FLUORESCENT_BUN_ALT = (By.XPATH, "//a[.//p[contains(text(), 'Флюоресцентная булка')]]") 
    # МОДАЛЬНОЕ ОКНО ИНГРЕДИЕНТА
    INGREDIENT_MODAL = (By.XPATH, '//h2[contains(text(), "Детали ингредиента")]/ancestor::div[contains(@class, "Modal_modal__contentBox")]')
    CLOSE_INGREDIENT_MODAL_BUTTON = (By.XPATH, "(//button[.//*[local-name()='path'][@fill-rule='evenodd']])[1]")
    
    # ЗАКАЗ
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title__2L34m') and contains(@class, 'text_type_digits-large')]")
    MODAL_ORDER_CLOSE_BUTTON = (By.XPATH, "(//button[contains(@class, 'Modal_modal__close__TnseK')])[1]")
    
    # КОНСТРУКТОР БУРГЕРА (ОБЛАСТЬ КУДА ПЕРЕТАСКИВАЕМ)
    CONSTRUCTOR_AREA = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    