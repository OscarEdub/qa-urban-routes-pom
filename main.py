import helpers
import data
from selenium import webdriver
from pages import UrbanRoutesPage


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(5)
        cls.page = UrbanRoutesPage(cls.driver)
        # Revisa que la URL no ha expirado
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Connected to the Urban Routes server")
        else:
            print("Cannot connect to Urban Routes. Check the server is on and still running")

    def test_set_route(self):
        self.driver.get(data.URBAN_ROUTES_URL)
        self.page.enter_locations(data.ADDRESS_FROM, data.ADDRESS_TO)
        assert self.page.get_from_location() == data.ADDRESS_FROM
        assert self.page.get_to_location() == data.ADDRESS_TO

    def test_select_plan(self):
        self.page.click_book_taxi()
        self.page.click_comfort()
        assert self.page.get_selected_tariff() == "Comfort"

    def test_fill_phone_number(self):
        self.page.enter_phone_number(data.PHONE_NUMBER)
        code = helpers.retrieve_phone_code(self.driver)
        print(code)
        self.page.enter_sms_code(code)
        assert self.page.get_saved_phone() == data.PHONE_NUMBER

    def test_fill_card(self):
        self.page.add_payment_method(data.CARD_NUMBER, data.CARD_CODE)
        assert self.page.get_saved_payment_method() == "Tarjeta"

    def test_comment_for_driver(self):
        self.page.add_comment(data.MESSAGE_FOR_DRIVER)
        assert self.page.get_comment() == data.MESSAGE_FOR_DRIVER

    def test_order_blanket_and_handkerchiefs(self):
        self.page.click_add_blankets_and_tissues()
        assert self.page.get_blanket_and_tissues_status() is True

    def test_order_2_ice_creams(self):
        self.page.add_2_ice_creams()
        assert self.page.get_ice_cream_amount() == "2"

    def test_car_search_model_appears(self):
        self.page.click_order_taxi()
        assert self.page.modal_visibility() is True

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

