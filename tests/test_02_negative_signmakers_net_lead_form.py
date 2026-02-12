# import pytest
# import time
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# from pages.signmakers_net_lead_page import SignmakersNetLeadPage
# from utils.report_writer import append_negative_table_header, append_negative_row
# URL = "https://signmakers.net/pages/signage"

# @pytest.fixture(scope="session", autouse=True)
# def setup_negative_table():
#     append_negative_table_header()

# def trigger_blur(driver, element):
#     """Simulate user tabbing out of a field to trigger frontend validation."""
#     ActionChains(driver).move_to_element(element).click().send_keys("\t").perform()

# @pytest.mark.parametrize("name,email,phone,expected_error,field", [
#     ("", "user@gmail.com", "12345", "Only alphabets are allowed.", "Name"),
#     ("Test", "jklm!", "12345", "Please enter a valid email address", "Email"),
#     ("Test", "valid@gmail.com", "abcd", "Phone number is required", "Phone"),
# ])
# def test_signmakers_net_lead_form_negative(driver, name, email, phone, expected_error, field):
#     page = SignmakersNetLeadPage(driver)
#     page.open(URL)
#     name_input = driver.find_element(By.ID, "name")
#     name_input.clear()
#     name_input.send_keys(name)
#     trigger_blur(driver, name_input)
#     email_input = driver.find_element(By.ID, "email")
#     email_input.clear()
#     email_input.send_keys(email)
#     trigger_blur(driver, email_input)
#     phone_input = driver.find_element(By.ID, "phone_number")
#     phone_input.clear()
#     phone_input.send_keys(phone)
#     trigger_blur(driver, phone_input)
#     page.fill_details("Negative test case")
#     page.submit()
#     error_xpath_map = {
#         "Name": "//input[@id='name']/following-sibling::div[@class='input-form-error']",
#         "Email": "//input[@id='email']/following-sibling::div[@class='input-form-error']",
#         "Phone": "//input[@id='phone_number']/following-sibling::div[@class='input-form-error']"
#     }
#     error_xpath = error_xpath_map.get(field)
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
#     invalid_fields = [field]
#     invalid_values = []
#     if field == "Name":
#         invalid_values.append(name if name else "(empty)")
#     elif field == "Email":
#         invalid_values.append(email)
#     elif field == "Phone":
#         invalid_values.append(phone)
#     append_negative_row(
#         site_name="Signmakers.net",
#         status=status,
#         invalid_fields=", ".join(invalid_fields),
#         invalid_values=", ".join(invalid_values),
#         expected_error=expected_error,
#         actual_error=actual_error,
#         visit_url=URL
#     )
