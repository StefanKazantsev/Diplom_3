import allure
from locators.locators_feed_order import FeedOrderLocators
from locators.locators_page_login import RecoveryPageLocators
from pages.base_page import BasePage


class PageFeedOrder(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Открываем главную страницу')
    def open_page(self, url):
        self.navigate(url)

    @allure.step('Нажимаем на кнопку профиля в хедере')
    def click_button_profile_header(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(FeedOrderLocators.locator_page_main_profile)

    @allure.step('Нажимаем на кнопку лента заказов')
    def click_button_lenta_order(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay_2)
        self.click_element(FeedOrderLocators.locator_button_lenta_order)

    @allure.step('Ожидаем надпись лента заказов ')
    def wait_tab_feed_order(self):
        self.wait_for_element_visible(FeedOrderLocators.locator_h1_feed_order)

    @allure.step('Нажимаем на первый заказ в ленте заказов')
    def click_first_order_feed_order(self):
        self.click_element(FeedOrderLocators.locator_first_order_feed_order)

    @allure.step('Получаем текущий url')
    def current_url(self):
        return self.get_current_url()

    @allure.step('Получаем ссылку из первого заказа в истории заказов')
    def get_href_first_order(self):
        href_value = self.find_element(FeedOrderLocators.locator_first_order_feed_order_href_first_order_feed_order).get_attribute("href")
        return href_value

    @allure.step('Заполняем поля email, password')
    def enter_email_password(self, email, password):
        self.enter_text(FeedOrderLocators.locator_email, email)
        self.enter_text(FeedOrderLocators.locator_password, password)

    @allure.step('Нажимаем на кнопку войти')
    def click_button_login(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(FeedOrderLocators.locator_button_login)

    @allure.step('Нажимаем на кнопку оформить заказ')
    def click_button_get_order(self):
        self.click_element(FeedOrderLocators.locator_button_get_order)

    @allure.step('Ожидаем окно принятого заказа ')
    def wait_modal_get_order(self):
        self.wait_for_element_visible(FeedOrderLocators.locator_modal_get_order)

    @allure.step('Получаем текст на окне принятого заказа')
    def get_text_modal_get_order(self):
        return self.get_text(FeedOrderLocators.locator_modal_get_order)

    @allure.step('Нажимаем на кнопку конструктор')
    def click_button_constructor(self):
        self.wait_for_element_invisible(RecoveryPageLocators.locator_overlay)
        self.click_element(FeedOrderLocators.locator_button_constructor)

    @allure.step("Добавление ингредиента в заказ")
    def add_ingredient_to_order(self):
        self.drag_and_drop(FeedOrderLocators.locator_bulka, FeedOrderLocators.locator_order_buscket)

    @allure.step('Получаем id на окне принятого заказа')
    def get_id_order_modal(self):
        self.wait_for_element_to_invisibility(FeedOrderLocators.locator_load_animation_moda_order)
        return self.get_text(FeedOrderLocators.locator_id_order)

    @allure.step('Закрываем модальное окно с ингредиентами')
    def click_close_modal(self):
        self.click_element(FeedOrderLocators.locator_button_close_modal)

    @allure.step('Ожидаем кнопки закрытия модального окна ')
    def wait_button_close_modal(self):
        self.wait_for_element_to_be_clickable(FeedOrderLocators.locator_button_close_modal)

    # тут надо бы поправить чтобы не было получения id первого заказа, а искало по всей таблице с заказами
    @allure.step('Получаем id заказа в ленте заказов')
    def get_id_order_feed_order(self):
        return self.get_text(FeedOrderLocators.locator_id_order_feed_order)

    @allure.step('Получаем общий счетчик заказов')
    def get_total_counter(self):
        return self.get_text(FeedOrderLocators.locator_total_counter)

    @allure.step('Получаем счетчик заказов за сегодня')
    def get_total_counter_today(self):
        return self.get_text(FeedOrderLocators.locator_total_counter_today)

    @allure.step('Получаем id заказа в работе')
    def get_id_order_in_work(self):
        return self.get_text(FeedOrderLocators.locator_in_work)

    @allure.step('Ожидаем id заказа в работе ')
    def wait_id_order_in_work(self):
        self.wait_for_element_visible(FeedOrderLocators.locator_in_work)
