from selenium.webdriver.common.by import By


class FeedOrderLocators:
    locator_page_main_profile = By.XPATH, ".//p[text() = 'Личный Кабинет']"
    locator_button_constructor = By.XPATH, ".//a/p[text()='Конструктор']"
    locator_button_lenta_order = By.XPATH, ".//p[text()='Лента Заказов']"
    locator_h1_feed_order = By.XPATH, ".//h1[text()= 'Лента заказов']"
    locator_first_order_feed_order = By.XPATH, ".//li[@class='OrderHistory_listItem__2x95r mb-6'][1]"
    locator_first_order_feed_order_href_first_order_feed_order = By.XPATH, "//li[contains(@class, 'OrderHistory_listItem__2x95r')][1]//a[contains(@class, 'OrderHistory_link__1iNby')]"
    locator_email = By.XPATH, "//input[@name='name' and @type='text']"
    locator_password = By.XPATH, ".//input[@name='Пароль' and @type='password']"
    locator_button_login = By.XPATH, ".//button[text()='Войти']"
    locator_button_get_order = By.XPATH, ".//button[text()= 'Оформить заказ']"
    locator_modal_get_order = By.XPATH, ".//p[text()= 'Ваш заказ начали готовить']"
    locator_bulka = By.XPATH, ".//img[@alt='Флюоресцентная булка R2-D3']"
    locator_order_buscket = (By.XPATH, "//div[contains(@class, 'BurgerConstructor_basket')]")
    locator_id_order = By.XPATH, ".//h2[@class='Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8']"
    locator_button_close_modal = By.XPATH, ".//button[@class='Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK' and @type='button']"
    locator_id_order_feed_order = By.XPATH, "//div/p[@class='text text_type_digits-default'][1]"
    locator_total_counter = By.XPATH, "//p[@class='OrderFeed_number__2MbrQ text text_type_digits-large']"
    locator_total_counter_today = By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p"
    locator_in_work = By.CSS_SELECTOR, "ul.OrderFeed_orderListReady__1YFem > li"
    locator_load_animation_moda_order = By.CSS_SELECTOR, "img[alt='loading animation']"
    locator_overlay = By.CSS_SELECTOR, "img.Modal_modal__loading__3534A"
    locator_overlay_2 = By.XPATH, "//div[@class='Modal_modal_overlay__x2ZCr']"
    locator_all_orders_ready_message = By.XPATH, f"//*[contains(text(), 'Все текущие заказы готовы!')]"



