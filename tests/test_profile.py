import allure
from pages.page_profile import PageProfile
from urls import Urls
from utils import register_new_user

@allure.feature("Тест профиля")
class TestOpenPageProfile:

    @allure.title('Тест, переход по клику на «Личный кабинет»')
    def test_open_page_profile(self, driver):
        new_user = register_new_user()
        open_login = PageProfile(driver)
        open_login.open_page(Urls.url_base)
        open_login.click_button_profile_header()
        open_login.enter_email_password(new_user["email"], new_user["password"])
        open_login.click_button_login()
        open_login.click_button_profile_header()
        open_login.wait_text_in_profile()

        assert open_login.get_value_login() == new_user["email"]

    @allure.title('Тест, переход в раздел «История заказов»')
    def test_open_history_order(self, driver):
        new_user = register_new_user()
        open_login = PageProfile(driver)
        open_login.open_page(Urls.url_base)
        open_login.click_button_profile_header()
        open_login.enter_email_password(new_user["email"], new_user["password"])
        open_login.click_button_login()
        open_login.click_button_profile_header()
        open_login.wait_text_in_profile()
        open_login.click_button_history_order()

        assert open_login.get_value_history_order() == 'История заказов'

    @allure.title('Тест, выход из аккаунта')
    def test_logout_profile(self, driver):
        new_user = register_new_user()
        open_login = PageProfile(driver)
        open_login.open_page(Urls.url_base)
        open_login.click_button_profile_header()
        open_login.enter_email_password(new_user["email"], new_user["password"])
        open_login.click_button_login()
        open_login.click_button_profile_header()
        open_login.wait_text_in_profile()
        open_login.click_button_logout()
        open_login.wait_text_in_logout()

        assert open_login.current_url() == Urls.url_login
