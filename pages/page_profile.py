import allure
from locators.locators_page_login import RecoveryPageLocators
from pages.base_page import BasePage
from locators.locators_page_profile import ProfilePageLocators


class PageProfile(BasePage):
    # локаторы

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('открываем главную страницу')
    def open_page(self, url):
        self.navigate(url)

    @allure.step('нажимаем на кнопку профиля в хедере')
    def click_button_profile_header(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(ProfilePageLocators.locator_page_main_profile)

    @allure.step('получаем текущий url')
    def current_url(self):
        return self.get_current_url()

    @allure.step('заполняем поле email, password')
    def enter_email_password(self, email, password):
        self.enter_text(ProfilePageLocators.locator_email, email)
        self.enter_text(ProfilePageLocators.locator_password, password)

    @allure.step('нажимаем на кнопку войти')
    def click_button_login(self):
        self.click_element(ProfilePageLocators.locator_button_login)

    @allure.step('ожидаем текст на странице профиля')
    def wait_text_in_profile(self):
        self.wait_for_element_visible(ProfilePageLocators.locator_text_in_profile)

    @allure.step('получаем значение в поле login')
    def get_value_login(self):
        return self.get_attribute(ProfilePageLocators.locator_filed_login)

    @allure.step('нажимаем на кнопку история заказов')
    def click_button_history_order(self):
        self.click_element(ProfilePageLocators.locator_button_history_order)

    @allure.step('получаем значение на странице история заказов')
    def get_value_history_order(self):
        return self.get_text(ProfilePageLocators.locator_button_history_order)

    @allure.step('нажимаем на кнопку выход')
    def click_button_logout(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(ProfilePageLocators.locator_button_logout)

    @allure.step('ожидаем текст на странице разлогина')
    def wait_text_in_logout(self):
        self.wait_for_element_visible(ProfilePageLocators.locator_text_in_page_login)
