# import pytest
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# from pages.signmakerz_lead_page import SignMakerzLeadPage
# from utils.report_writer import append_negative_table_header, append_negative_row
# URL = "https://www.signmakerz.com/pages/signmakerz-info"

# @pytest.fixture(scope="session", autouse=True)
# def setup_negative_table():
#     append_negative_table_header()

# def activate_and_type(driver, field_id, value):
#     """Click to activate readonly field, then type value."""
#     input_element = driver.find_element(By.ID, field_id)
#     input_element.click()
#     input_element.clear()
#     input_element.send_keys(value)

# @pytest.mark.parametrize("name,email,phone,expected_error", [
#     ("", "zainab@", "12345", "Only alphabets are allowed."),
#     ("Test", "!hello.", "12345", "Invalid email format"),
#     ("Test", "zainab@gmail.com", "abcd", "Only numeric digits allowed."),
# ])
# def test_signmakerz_lead_form_negative(driver, name, email, phone, expected_error):
#     page = SignMakerzLeadPage(driver)
#     page.open(URL)

#     activate_and_type(driver, "name", name)
#     activate_and_type(driver, "email", email)
#     activate_and_type(driver, "phone_number", phone)
#     page.fill_details("Negative test case")
#     page.submit()
#     error_xpath_map = {
#         "Only alphabets are allowed.": "//div[@id='nameError']//div[@class='input-form-error']",
#         "Invalid email format": "//div[@id='emailError']//div[@class='input-form-error']",
#         "Only numeric digits allowed.": "//div[@id='phone_numberError']//div[@class='input-form-error']"
#     }
#     error_xpath = error_xpath_map.get(expected_error)
#     actual_error = ""
#     status = "fail"

#     try:
#         error_element = WebDriverWait(driver, 5).until(
#             EC.visibility_of_element_located((By.XPATH, error_xpath))
#         )
#         actual_error = error_element.text.strip()
#         status = "pass" if actual_error else "fail"
#     except Exception:
#         actual_error = "No error message"

#     invalid_fields = []
#     invalid_values = []

#     if not name.strip():
#         invalid_fields.append("Name")
#         invalid_values.append("(empty)")
#     elif expected_error == "Only alphabets are allowed.":
#         invalid_fields.append("Name")
#         invalid_values.append(name)

#     if expected_error == "Invalid email format":
#         invalid_fields.append("Email")
#         invalid_values.append(email)

#     if expected_error == "Only numeric digits allowed.":
#         invalid_fields.append("Phone")
#         invalid_values.append(phone)

#     append_negative_row(
#         site_name="SignMakerz",
#         status=status,
#         invalid_fields=", ".join(invalid_fields),
#         invalid_values=", ".join(invalid_values),
#         expected_error=expected_error,
#         actual_error=actual_error,
#         visit_url=URL
#     )
