from selenium.webdriver.common.by import By


class RecoveryPageLocators:
    locator_page_main_profile = By.XPATH, ".//p[text() = 'Личный Кабинет']"
    locator_page_main_profile2 = By.XPATH, "//a[@href='/account']"

    locator_page_profile_button_recoverypass = By.XPATH, "//a[text() = 'Восстановить пароль']"
    locator_button_recovery = By.XPATH, "/html/body/div/div/main/div/form/button"


    locator_page_recovery_pass_button_recovery = By.XPATH, "/html/body/div/div/main/div/form/fieldset/div/div/input"

    locator_name_recovery_pass = By.XPATH, "//h2[text() = 'Восстановление пароля']"
    locator_button_save = By.XPATH, ".//button[text() = 'Сохранить']"
    locator_field_pass = By.XPATH, ".//input[@type='password']"
    locator_open_locator_field_pass = By.XPATH, ".//input[@name='Введите новый пароль' and @type='text']"
    locator_button_visible_pass = By.XPATH, ".//div[@class='input__icon input__icon-action']"
    locator_overlay = By.CSS_SELECTOR, "img.Modal_modal__loading__3534A"
    locator_overlay_2 = By.XPATH, "//div[@class='Modal_modal_overlay__x2ZCr']"
