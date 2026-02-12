# import pytest
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.signize_us_lead_page import SignizeLeadPage
# from utils.report_writer import append_negative_table_header, append_negative_row

# URL = "https://signize.us/pages/custom-business-sign"

# @pytest.fixture(scope="session", autouse=True)
# def setup_negative_table():
#     append_negative_table_header()
# @pytest.mark.parametrize("name,email,phone,expected_error,field", [
#     ("", "user@gmail.com", "12345", "Name is required", "Name"),
#     ("Test", "jklm!", "12345", "Invalid email format", "Email"),
#     ("Test", "valid@gmail.com", "abcd", "Phone must be numeric", "Phone"),
# ])
# def test_signize_lead_form_negative(driver, name, email, phone, expected_error, field):
#     page = SignizeLeadPage(driver)
#     page.open(URL)
#     page.fill_name(name)
#     page.fill_email(email)
#     page.fill_phone(phone)
#     page.fill_details("Negative test case")
#     page.submit()
#     error_xpath_map = {
#         "Name": "//input[@id='name_at_lead']/following-sibling::div[@class='input-form-error']",
#         "Email": "//input[@id='email_at_lead']/following-sibling::div[@class='input-form-error']",
#         "Phone": "//input[@id='phone_number_at_lead']/following-sibling::div[@class='input-form-error']"
#     }
#     error_xpath = error_xpath_map.get(field)
#     actual_error = ""
#     status = "fail"
#     try:
#         error_element = WebDriverWait(driver, 5).until(
#             EC.presence_of_element_located((By.XPATH, error_xpath))
#         )
#         actual_error = error_element.text.strip()
#         if expected_error.strip().lower() == actual_error.strip().lower():
#             status = "pass"
#     except Exception as e:
#         actual_error = "No error shown"
#     invalid_fields = [field]
#     invalid_values = []
#     if field == "Name":
#         invalid_values.append(name if name else "(empty)")
#     elif field == "Email":
#         invalid_values.append(email)
#     elif field == "Phone":
#         invalid_values.append(phone)
#     append_negative_row(
#         site_name="Signize US",
#         status=status,
#         invalid_fields=", ".join(invalid_fields),
#         invalid_values=", ".join(invalid_values),
#         expected_error=expected_error,
#         actual_error=actual_error,
#         visit_url=URL
#     )
