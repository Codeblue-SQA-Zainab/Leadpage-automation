
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SignsIncLeadPage:
    SUCCESS_TEXT = (By.XPATH, "//*[contains(text(), 'Thank You')]")

    NAME_INPUT = (By.XPATH, "//label[contains(., 'Full Name')]/following::input[1]")
    EMAIL_INPUT = (By.XPATH, "//label[contains(., 'Email Address')]/following::input[1]")
    PHONE_INPUT = (By.XPATH, "//label[contains(., 'Phone Number')]/following::input[1]")
    DETAILS_TEXTAREA = (By.XPATH, "//label[contains(., 'Details')]/following::textarea[1]")

    PLACEMENT_INDOOR = (By.XPATH, "//*[contains(text(), 'INDOOR')]")
    PLACEMENT_OUTDOOR = (By.XPATH, "//*[contains(text(), 'OUTDOOR')]")

    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")

    SUBMIT_BTN = (By.XPATH, "//button[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'quote')]")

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

    def select_placements(self, indoor=True, outdoor=False):
        if indoor:
            self._check(self.PLACEMENT_INDOOR)
        if outdoor:
            self._check(self.PLACEMENT_OUTDOOR)

    def select_mockup_types(self, label_text: str):
        """Select a mockup checkbox by its visible label text."""
        locator = (By.XPATH, f"//*[contains(text(), '{label_text}')]")
        el = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", el)

    def upload_image(self, path: str):
        el = self.wait.until(EC.presence_of_element_located(self.FILE_INPUT))
        self.driver.execute_script("arguments[0].style.display = 'block';", el)
        el.send_keys(path)

    def submit(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BTN))
        btn.click()

    def success_visible(self) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(self.SUCCESS_TEXT))
            return True
        except:
            return False

    # Helpers
    def _type(self, locator, value: str):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        el.clear()
        el.send_keys(value)

    def _check(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", el)
