from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys

class UrbanRoutesPage:
    FROM_LOCATOR = (By.ID, "from")
    TO_LOCATOR = (By.ID, "to")
    BOOK_TAXI_BUTTON = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')
    COMFORT_LOCATOR = (By.XPATH, '//div[contains(text(), "Comfort")]')
    SELECTED_TARIFF = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title"]')
    ADD_PHONE_NUMBER_MODAL = (By.XPATH, '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')
    ADD_PHONE_NUMBER_FIELD = (By.ID, 'phone')
    NEXT_BUTTON_IN_PHONE_FIELD = (By.CSS_SELECTOR, '.full')
    CODE_SMS_FIELD = (By.ID, 'code')
    CONFIRM_CODE_SMS = (By.XPATH, '//button[contains(text(), "Confirmar")]')
    SAVED_PHONE_IN_FORM = (By.CLASS_NAME, 'np-text')
    ADD_PAYMENT_METHOD_MODAL = (By.XPATH,
'//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')
    ADD_CARD_BUTTON = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')
    ENTER_CARD_FIELD = (By.ID, 'number')
    ENTER_CVV_FIELD = (By.XPATH, '//input[@class="card-input" and @id="code"]')
    ADD_CONFIRMATION_BUTTON = (By.XPATH, '//button[contains(text(), "Agregar")]')
    TYPE_OF_PAYMENT_METHOD_SAVED_LOCATOR = (By.CLASS_NAME, 'pp-value-text')
    CLOSE_BUTTON_PAYMENT_MODAL = (By.XPATH, "//div[contains(@class,'payment-picker') and contains(@class,'open')]//button[contains(@class,'close-button')]")
    COMMENT_FIELD = (By.ID, 'comment')
    BLANKET_AND_TISSUES_OPTION= (By.CLASS_NAME, 'switch')
    BLANKET_AND_TISSUES_STATUS = (By.CLASS_NAME, 'switch-input')
    ADD_ICECREAM_BUTTON = (By.CLASS_NAME, 'counter-plus')
    ICECREAM_AMOUNT = (By.CLASS_NAME, 'counter-value')
    ORDER_TAXI_BUTTON = (By.CLASS_NAME, 'smart-button-wrapper')
    SEARCH_CAR_MODAL = (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_locations(self, from_address, to_address):
        from_field = self.wait.until(EC.visibility_of_element_located(self.FROM_LOCATOR))
        from_field.send_keys(from_address)
        to_field = self.wait.until(EC.visibility_of_element_located(self.TO_LOCATOR))
        to_field.send_keys(to_address)

    def get_from_location(self):
        from_field = self.wait.until(EC.visibility_of_element_located(self.FROM_LOCATOR))
        return from_field.get_property("value")

    def get_to_location(self):
        to_field = self.wait.until(EC.visibility_of_element_located(self.TO_LOCATOR))
        return to_field.get_property("value")

    def click_book_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.BOOK_TAXI_BUTTON)).click()

    def click_comfort(self):
        self.wait.until(EC.element_to_be_clickable(self.COMFORT_LOCATOR)).click()

    def get_selected_tariff(self):
        tariff_text = self.wait.until(EC.visibility_of_element_located(self.SELECTED_TARIFF))
        return tariff_text.text

    def enter_phone_number(self, phone_number):
        self.wait.until(EC.element_to_be_clickable(self.ADD_PHONE_NUMBER_MODAL)).click()
        phone_field = self.wait.until(EC.visibility_of_element_located(self.ADD_PHONE_NUMBER_FIELD))
        phone_field.send_keys(phone_number)
        self.wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON_IN_PHONE_FIELD)).click()

    def enter_sms_code(self,sms_code):
        code_phone_field = self.wait.until(EC.visibility_of_element_located(self.CODE_SMS_FIELD))
        code_phone_field.send_keys(sms_code)
        self.wait.until(EC.element_to_be_clickable(self.CONFIRM_CODE_SMS)).click()

    def get_saved_phone(self):
        saved_phone = self.wait.until(EC.visibility_of_element_located(self.SAVED_PHONE_IN_FORM))
        return saved_phone.text

    def add_payment_method(self, card_number, cvv):
        self.wait.until(EC.element_to_be_clickable(self.ADD_PAYMENT_METHOD_MODAL)).click()
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_BUTTON)).click()
        card_field = self.wait.until(EC.visibility_of_element_located(self.ENTER_CARD_FIELD))
        card_field.send_keys(card_number)
        cvv_field = self.wait.until(EC.visibility_of_element_located(self.ENTER_CVV_FIELD))
        cvv_field.send_keys(cvv, Keys.TAB)
        self.wait.until(EC.element_to_be_clickable(self.ADD_CONFIRMATION_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.CLOSE_BUTTON_PAYMENT_MODAL)).click()


    def get_saved_payment_method(self):
        saved_card = self.wait.until(EC.visibility_of_element_located(self.TYPE_OF_PAYMENT_METHOD_SAVED_LOCATOR))
        return saved_card.text

    def add_comment(self,comment):
        comment_element = self.wait.until(EC.visibility_of_element_located(self.COMMENT_FIELD))
        comment_element.send_keys(comment)

    def get_comment(self):
        comment = self.wait.until(EC.visibility_of_element_located(self.COMMENT_FIELD))
        return comment.get_property("value")

    def click_add_blankets_and_tissues(self):
        self.wait.until(EC.element_to_be_clickable(self.BLANKET_AND_TISSUES_OPTION)).click()

    def get_blanket_and_tissues_status(self):
        blanket_and_tissues = self.wait.until(EC.presence_of_element_located(self.BLANKET_AND_TISSUES_STATUS))
        return blanket_and_tissues.is_selected()

    def add_2_ice_creams(self):
        for i in range(2):
            self.wait.until(EC.element_to_be_clickable(self.ADD_ICECREAM_BUTTON)).click()

    def get_ice_cream_amount(self):
        ice_creams = self.wait.until(EC.visibility_of_element_located(self.ICECREAM_AMOUNT))
        return ice_creams.text

    def click_order_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_TAXI_BUTTON)).click()

    def modal_visibility(self):
        return self.wait.until(EC.visibility_of_element_located(self.SEARCH_CAR_MODAL)).is_displayed()

