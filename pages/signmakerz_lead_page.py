from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SignMakerzLeadPage:
 
    SUCCESS_TEXT = (By.XPATH, "//*[contains(text(), 'Thank You')]")


    NAME_INPUT = (By.XPATH, "//label[contains(., 'Name')]/following::input[1]")
    EMAIL_INPUT = (By.XPATH, "//label[contains(., 'Email')]/following::input[1]")
    PHONE_INPUT = (By.XPATH, "//label[contains(., 'Phone')]/following::input[1]")
    DETAILS_TEXTAREA = (By.XPATH, "//label[contains(., 'Details')]/following::textarea[1]")

    PLACEMENT_INDOOR = (By.XPATH, "//label[contains(., 'Indoor')]")
    PLACEMENT_OUTDOOR = (By.XPATH, "//label[contains(., 'Outdoor')]")

    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")

  
    SUBMIT_BTN = (By.XPATH, "//button[contains(., 'Get Free Quotes') or contains(., 'Get Free Quote')]")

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
        """
        Select a specific mockup checkbox by its visible label text.
        Example: page.select_mockup("2D Letter Sign")
        """
        try:
            locator = (By.XPATH, f"//label[contains(., '{label_text}')]")
            el = self.wait.until(EC.element_to_be_clickable(locator))
            self.driver.execute_script("arguments[0].click();", el)
        except Exception as e:
            print(f"Could not select mockup '{label_text}': {e}")

    def upload_image(self, path: str):
        el = self.wait.until(EC.presence_of_element_located(self.FILE_INPUT))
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

    def _type(self, locator, value: str):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        el.clear()
        el.send_keys(value)

    def _check(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", el)
