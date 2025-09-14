import allure
from locators.locators_page_login import RecoveryPageLocators
from pages.base_page import BasePage
from locators.locators_main import MainLocators


class PageMain(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('открываем главную страницу')
    def open_page(self, url):
        self.navigate(url)

    @allure.step('нажимаем на кнопку профиля в хедере')
    def click_button_profile_header(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(MainLocators.locator_page_main_profile)

    @allure.step('нажимаем на кнопку конструктор')
    def click_button_constructor(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(MainLocators.locator_button_constructor)

    @allure.step('ожидаем булку в таблице')
    def wait_tab_bulka(self):
        self.wait_for_element_visible(MainLocators.locator_tab_bulka)

    @allure.step('нажимаем на кнопку лента заказов')
    def click_button_lenta_order(self):
        self.click_element(MainLocators.locator_button_lenta_order)

    @allure.step('получаем текущий url')
    def current_url(self):
        return self.get_current_url()

    @allure.step('ожидаем надпись лента заказов ')
    def wait_tab_feed_order(self):
        self.wait_for_element_visible(MainLocators.locator_h1_feed_order)

    @allure.step('получаем значение на странице история заказов')
    def get_value_feed_order(self):
        return self.get_text(MainLocators.locator_text_feed_order)

    @allure.step('нажимаем на булку')
    def click_bulka(self):
        self.click_element(MainLocators.locator_bulka)

    @allure.step('получаем значение на всплывающем окне ингредиента')
    def get_value_modal_ingredient(self):
        return self.get_text(MainLocators.locator_modal_text_ingredient)

    @allure.step('ожидаем всплывающее окно ')
    def wait_modal_ingredient(self):
        self.wait_for_element_visible(MainLocators.locator_modal_text_ingredient)

    @allure.step('закрываем модальное окно с ингредиентами')
    def click_close_modal(self):
        self.click_element(MainLocators.locator_button_close_modal)

    @allure.step('получаем название булки')
    def get_name_bulka(self):
        return self.get_attribute_alt(MainLocators.locator_bulka)

    @allure.step("Добавление ингредиента в заказ")
    def add_ingredient_to_order(self):
        self.drag_and_drop(MainLocators.locator_bulka, MainLocators.locator_order_buscket)

    @allure.step('получаем индивидуальный каунтер')
    def get_counter_ingredient(self):
        return self.get_text(MainLocators.locator_individual_counter)

    @allure.step('заполняем поле email, password')
    def enter_email_password(self, email, password):
        self.enter_text(MainLocators.locator_email, email)
        self.enter_text(MainLocators.locator_password, password)

    @allure.step('нажимаем на кнопку войти')
    def click_button_login(self):
        self.click_element(MainLocators.locator_button_login)

    @allure.step('нажимаем на кнопку оформить заказ')
    def click_button_get_order(self):
        self.click_element(MainLocators.locator_button_get_order)

    @allure.step('ожидаем окно принятого заказа ')
    def wait_modal_get_order(self):
        self.wait_for_element_visible(MainLocators.locator_modal_get_order)

    @allure.step('получаем текст на окне принятого заказа')
    def get_text_modal_get_order(self):
        return self.get_text(MainLocators.locator_modal_get_order)
