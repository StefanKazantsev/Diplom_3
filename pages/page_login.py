import allure
from pages.base_page import BasePage
from locators.locators_page_login import RecoveryPageLocators


class PageLogin(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Открываем главную страницу')
    def open_page(self, url):
        self.navigate(url)

    @allure.step('Ожидаем кнопки сохранить на экране восстановления пароля')
    def wait_recovery_pass(self):
        self.wait_for_element_visible(RecoveryPageLocators.locator_button_save)

    @allure.step('Получаем текущий url')
    def current_url(self):
        return self.get_current_url()

    @allure.step('Нажимаем на кнопку восстановить пароль')
    def click_button_recoverypass(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(RecoveryPageLocators.locator_page_profile_button_recoverypass)

    @allure.step('Нажимаем на кнопку восстановить пароль')
    def click_button_recovery_pass(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(RecoveryPageLocators.locator_button_recovery)

    @allure.step('Заполняем поле email')
    def enter_email(self, email):
        self.enter_text(RecoveryPageLocators.locator_page_recovery_pass_button_recovery, email)

    @allure.step('Ожидаем кнопки сохранить на экране восстановления пароля')
    def wait_recovery_pass(self):
        self.wait_for_element_visible(RecoveryPageLocators.locator_button_save)

    @allure.step('Заполняем поле password')
    def enter_password(self, password):
        self.enter_text(RecoveryPageLocators.locator_field_pass, password)

    @allure.step('Нажимаем на кнопку показать пароль')
    def click_button_visible_pass(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(RecoveryPageLocators.locator_button_visible_pass)

    @allure.step('Получаем значение в поле password')
    def get_value_pass(self):
        return self.get_attribute(RecoveryPageLocators.locator_open_locator_field_pass)