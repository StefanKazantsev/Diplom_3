from selenium.webdriver.common.by import By


class MainLocators:
    locator_page_main_profile = By.XPATH, ".//p[text() = 'Личный Кабинет']"
    locator_button_constructor = By.XPATH, ".//a/p[text()='Конструктор']"
    locator_tab_bulka = By.XPATH, ".//span[text()='Булки']"
    locator_button_lenta_order = By.XPATH, ".//p[text()='Лента Заказов']"
    locator_h1_feed_order = By.XPATH, ".//h1[text()= 'Лента заказов']"
    locator_text_feed_order = By.XPATH, ".//p[text()='Выполнено за все время:']"
    locator_modal_text_ingredient = By.XPATH, ".//h2[text()='Детали ингредиента']"
    locator_bulka = By.XPATH, ".//img[@alt='Флюоресцентная булка R2-D3']"
    locator_button_close_modal = By.XPATH, ".//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK' and @type='button']"
    locator_order_buscket = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket')]")
    locator_individual_counter = (By.CSS_SELECTOR, "p[class^='counter_counter__num']")
    locator_email = By.XPATH, "//input[@name='name' and @type='text']"
    locator_password = By.XPATH, ".//input[@name='Пароль' and @type='password']"
    locator_button_login = By.XPATH, ".//button[text()='Войти']"
    locator_button_get_order = By.XPATH, ".//button[text()= 'Оформить заказ']"
    locator_modal_get_order = By.XPATH, ".//p[text()= 'Ваш заказ начали готовить']"
    locator_overlay = By.CSS_SELECTOR, "img.Modal_modal__loading__3534A"
