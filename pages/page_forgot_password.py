import allure
from pages.base_page import BasePage
from locators.locators_page_forgot_password import LocatorsPageForgotPassword


class PageLogin(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('ожидаем кнопки сохранить на экране восстановления пароля')
    def wait_recovery_pass(self):
        self.wait_for_element_visible(LocatorsPageForgotPassword.locator_button_save)

    @allure.step('нажимаем на кнопку восстановить пароль')
    def click_button_recoverypass(self):
        self.wait_for_element_invisible(LocatorsPageForgotPassword.locator_overlay)
        self.click_element(LocatorsPageForgotPassword.locator_page_profile_button_recoverypass)

    @allure.step('нажимаем на кнопку восстановить пароль')
    def click_button_recovery_pass(self):
        self.wait_for_element_invisible(LocatorsPageForgotPassword.locator_overlay)
        self.click_element(LocatorsPageForgotPassword.locator_button_recovery)

    @allure.step('заполняем поле email')
    def enter_email(self, email):
        self.enter_text(LocatorsPageForgotPassword.locator_page_recovery_pass_button_recovery, email)

    @allure.step('ожидаем кнопки сохранить на экране восстановления пароля')
    def wait_recovery_pass(self):
        self.wait_for_element_visible(LocatorsPageForgotPassword.locator_button_save)

    @allure.step('заполняем поле password')
    def enter_password(self, password):
        self.enter_text(LocatorsPageForgotPassword.locator_field_pass, password)

    @allure.step('нажимаем на кнопку показать пароль')
    def click_button_visible_pass(self):
        self.wait_for_element_invisible(LocatorsPageForgotPassword.locator_overlay)
        self.click_element(LocatorsPageForgotPassword.locator_button_visible_pass)

    @allure.step('получаем значение в поле password')
    def get_value_pass(self):
        return self.get_attribute(LocatorsPageForgotPassword.locator_open_locator_field_pass)
