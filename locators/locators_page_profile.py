from selenium.webdriver.common.by import By


class ProfilePageLocators:
    locator_page_main_profile = By.XPATH, ".//p[text() = 'Личный Кабинет']"
    locator_email = By.XPATH, "//input[@name='name' and @type='text']"
    locator_password = By.XPATH, ".//input[@name='Пароль' and @type='password']"
    locator_button_login = By.XPATH, ".//button[text()='Войти']"
    locator_text_in_profile = By.XPATH, ".//p[text()='В этом разделе вы можете изменить свои персональные данные']"
    locator_filed_login = By.XPATH, ".//input[@type='text' and @name='name']"
    locator_button_history_order = By.XPATH, ".//a[text()='История заказов']"
    locator_button_logout = By.XPATH, ".//button[text()='Выход']"
    locator_text_in_page_login = By.XPATH, ".//h2[text()='Вход']"
    locator_overlay = By.CSS_SELECTOR, "img.Modal_modal__loading__3534A"
