import allure
from pages.page_main import PageMain
from urls import Urls
from utils import register_new_user


@allure.feature("Тест основного функционала")
class TestMainPage:

    @allure.title('Тест, переход по клику на «Конструктор»')
    def test_open_main_constructor(self, driver):
        open_main = PageMain(driver)
        open_main.open_page(Urls.url_base)
        open_main.click_button_profile_header()
        open_main.click_button_constructor()
        open_main.wait_tab_bulka()

        assert open_main.current_url() == Urls.url_base

    @allure.title('Тест, переход по клику на «Лента заказов»')
    def test_open_main_feed_order(self, driver):
        open_main = PageMain(driver)
        open_main.open_page(Urls.url_base)
        open_main.click_button_profile_header()
        open_main.click_button_constructor()
        open_main.wait_tab_bulka()
        open_main.click_button_lenta_order()
        open_main.wait_tab_feed_order()

        assert open_main.get_value_feed_order() == "Выполнено за все время:"

    @allure.title('Тест, если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_open_main_click_ingredient(self, driver):
        open_main = PageMain(driver)
        open_main.open_page(Urls.url_base)
        open_main.click_button_profile_header()
        open_main.click_button_constructor()
        open_main.wait_tab_bulka()
        open_main.click_bulka()
        open_main.wait_modal_ingredient()

        assert open_main.get_value_modal_ingredient() == "Детали ингредиента"

    @allure.title('Тест, всплывающее окно закрывается кликом по крестику')
    def test_open_main_click_close_modal_ingredient(self, driver):
        open_main = PageMain(driver)
        open_main.open_page(Urls.url_base)
        open_main.click_button_profile_header()
        open_main.click_button_constructor()
        open_main.wait_tab_bulka()
        open_main.click_bulka()
        open_main.wait_modal_ingredient()
        open_main.click_close_modal()
        open_main.wait_tab_bulka()

        assert open_main.get_name_bulka() == "Флюоресцентная булка R2-D3"

    @allure.title('Тест, при добавлении ингредиента в заказ, увеличивается каунтер данного ингредиента')
    def test_open_main_take_ingredient(self, driver):
        open_main = PageMain(driver)
        open_main.open_page(Urls.url_base)
        open_main.click_button_constructor()
        open_main.add_ingredient_to_order()

        assert open_main.get_counter_ingredient() > "0"

    @allure.title('Тест, залогиненный пользователь может оформить заказ')
    def test_open_main_take_ingredient(self, driver):
        new_user = register_new_user()
        open_main = PageMain(driver)
        open_main.open_page(Urls.url_base)
        open_main.click_button_profile_header()
        open_main.enter_email_password(new_user["email"], new_user["password"])
        open_main.click_button_login()
        open_main.click_button_constructor()
        open_main.add_ingredient_to_order()
        open_main.click_button_get_order()
        open_main.wait_modal_get_order()

        assert open_main.get_text_modal_get_order() == 'Ваш заказ начали готовить'