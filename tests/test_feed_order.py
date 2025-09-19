from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
import allure
from pages.page_feed_order import PageFeedOrder
from urls import Urls
from utils import register_new_user



@allure.feature("Тест Ленты заказов")
class TestFeedOrderPage:

    @allure.title('Тест если кликнуть на заказ, откроется всплывающее окно с деталями')
    def test_feed_order_open_order_detailed(self, driver):
        open_feed = PageFeedOrder(driver)
        open_feed.navigate(Urls.url_base)
        open_feed.click_button_profile_header()
        open_feed.click_button_lenta_order()
        open_feed.wait_tab_feed_order()
        open_feed.click_first_order_feed_order()

        assert open_feed.get_current_url() == open_feed.get_href_first_order()

    @allure.title('Тест заказы пользователя из раздела «История заказов» отображаются на странице «Лента заказов»')
    def test_feed_order_history_order(self, driver):
        new_user = register_new_user()
        open_feed = PageFeedOrder(driver)
        open_feed.navigate(Urls.url_login)
        open_feed.enter_email_password(new_user["email"], new_user["password"])
        open_feed.click_button_login()
        open_feed.click_button_constructor()
        open_feed.add_ingredient_to_order()
        open_feed.click_button_get_order()
        open_feed.wait_modal_get_order()
        id_in_modal = open_feed.get_id_order_modal()
        open_feed.click_close_modal()
        open_feed.click_button_lenta_order()
        open_feed.wait_tab_feed_order()
        id_in_feed_order = open_feed.get_id_order_feed_order()

        assert id_in_modal in id_in_feed_order

    @allure.title('Тест при создании нового заказа счётчик Выполнено за всё время увеличивается')
    def test_feed_order_total_counter(self, driver):
        new_user = register_new_user()
        open_feed = PageFeedOrder(driver)
        open_feed.navigate(Urls.url_base)
        open_feed.click_button_lenta_order()
        open_feed.wait_tab_feed_order()
        frist_total = open_feed.get_total_counter()
        open_feed.navigate(Urls.url_login)
        open_feed.enter_email_password(new_user["email"], new_user["password"])
        open_feed.click_button_login()
        open_feed.click_button_constructor()
        open_feed.add_ingredient_to_order()
        open_feed.click_button_get_order()
        open_feed.wait_modal_get_order()
        open_feed.wait_button_close_modal()
        open_feed.click_close_modal()
        open_feed.click_button_lenta_order()
        open_feed.wait_tab_feed_order()
        second_total = open_feed.get_total_counter()

        assert frist_total < second_total

    @allure.title('Тест при создании нового заказа счётчик Выполнено за сегодня увеличивается')
    def test_feed_order_counter_today(self, driver):
        new_user = register_new_user()
        open_feed = PageFeedOrder(driver)
        open_feed.navigate(Urls.url_base)
        open_feed.click_button_lenta_order()
        open_feed.wait_tab_feed_order()
        frist_total_today = open_feed.get_total_counter_today()
        open_feed.navigate(Urls.url_login)
        open_feed.enter_email_password(new_user["email"], new_user["password"])
        open_feed.click_button_login()
        open_feed.click_button_constructor()
        open_feed.add_ingredient_to_order()
        open_feed.click_button_get_order()
        open_feed.wait_modal_get_order()
        open_feed.wait_button_close_modal()
        open_feed.click_close_modal()
        open_feed.click_button_lenta_order()
        open_feed.wait_tab_feed_order()
        second_total_today = open_feed.get_total_counter_today()

        assert frist_total_today < second_total_today

    @allure.title('Тест после оформления заказа его номер появляется в разделе В работе')
    def test_feed_order_id_in_work(self, driver):
        new_user = register_new_user()
        open_feed = PageFeedOrder(driver)
        open_feed.navigate(Urls.url_login)
        open_feed.enter_email_password(new_user["email"], new_user["password"])
        open_feed.click_button_login()
        open_feed.click_button_constructor()
        open_feed.add_ingredient_to_order()
        open_feed.click_button_get_order()
        open_feed.wait_modal_get_order()
        id_order_modal = open_feed.get_id_order_modal()
        open_feed.click_close_modal()
        open_feed.click_button_lenta_order()
        open_feed.wait_tab_feed_order()
        open_feed.wait_for_not_all_orders_ready()
        open_feed.wait_id_order_in_work()
        id_order_in_work = open_feed.get_id_order_in_work()

        assert id_order_modal in id_order_in_work
