import allure
from pages.page_forgot_password import PageLogin
from test_data import TestData
from urls import Urls


@allure.feature("Тест сброса пароля")
class TestOpenPageRecovery:

    @allure.title('Тест перехода на страницу сброса пароля')
    def test_open_page_recovery(self, driver):
        open_page = PageLogin(driver)
        open_page.navigate(Urls.url_login)
        open_page.click_button_recoverypass()

        assert open_page.get_current_url() == Urls.url_recovery_pass

    @allure.title('Тест ввод почты и нажатие на кнопку «Восстановить»')
    def test_click_button_recovery(self, driver):
        open_page = PageLogin(driver)
        open_page.navigate(Urls.url_recovery_pass)
        open_page.enter_email(TestData.test_email)
        open_page.click_button_recovery_pass()
        open_page.wait_recovery_pass()

        assert open_page.get_current_url() == Urls.url_recovery_pass_email_pass

    @allure.title('Тест клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его')
    def test_click_visible_pass(self, driver):
        open_page = PageLogin(driver)
        open_page.navigate(Urls.url_login)
        open_page.click_button_recoverypass()
        open_page.enter_email(TestData.test_email)
        open_page.click_button_recovery_pass()
        open_page.wait_recovery_pass()
        open_page.enter_password(TestData.test_pass)
        open_page.click_button_visible_pass()

        assert open_page.get_value_pass() == TestData.test_pass
