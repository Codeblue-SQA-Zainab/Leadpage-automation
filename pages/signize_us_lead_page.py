# pages/signize_lead_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SignizeLeadPage:
    SUCCESS_TEXT = (By.ID, "submitSuccess_at_lead")

    NAME_INPUT = (By.ID, "name_at_lead")
    EMAIL_INPUT = (By.ID, "email_at_lead")
    PHONE_INPUT = (By.ID, "phone_number_at_lead")
    DETAILS_TEXTAREA = (By.ID, "details_at_lead")

    MOCKUP_CONTAINER = (By.ID, "checkboxContainer_at_lead")
    FILE_INPUT = (By.ID, "fileInput_at_lead")
    SUBMIT_BTN = (By.XPATH, "//button[contains(@class,'submitButton')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 12)

    def open(self, url: str):
        self.driver.get(url)
        self.wait.until(EC.presence_of_element_located(self.SUBMIT_BTN))

    def fill_name(self, value: str):
        self._type(self.NAME_INPUT, value)

    def fill_email(self, value: str):
        self._type(self.EMAIL_INPUT, value)

    def fill_phone(self, value: str):
        self._type(self.PHONE_INPUT, value)

    def fill_details(self, value: str):
        self._type(self.DETAILS_TEXTAREA, value)

    def select_mockup_types(self, mockup_id: str):
        locator = (By.XPATH, f"//label[@for='{mockup_id}']")
        el = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", el)

    def upload_image(self, path: str):
        el = self.wait.until(EC.presence_of_element_located(self.FILE_INPUT))
        self.driver.execute_script("arguments[0].classList.remove('d-none');", el)
        el.send_keys(path)
        self.wait.until(lambda d: el.get_attribute("value") != "")

    def submit(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BTN))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        self.driver.execute_script("arguments[0].click();", btn)

    def success_visible(self) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(self.SUCCESS_TEXT))
            return True
        except:
            return False

    def _type(self, locator, value: str):
        el = self.wait.until(EC.presence_of_element_located(locator))
        try:
            el.clear()
            el.send_keys(value)
        except:
            self.driver.execute_script("arguments[0].value = arguments[1];", el, value)
        self.driver.execute_script("""
            arguments[0].dispatchEvent(new Event('focus', { bubbles: true }));
            arguments[0].dispatchEvent(new KeyboardEvent('keydown', { bubbles: true }));
            arguments[0].dispatchEvent(new KeyboardEvent('keyup', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            arguments[0].dispatchEvent(new Event('blur', { bubbles: true }));
        """, el, value)
    