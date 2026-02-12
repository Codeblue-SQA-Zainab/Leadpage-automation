# import os
# import time
# import pytest
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# from pages.signs_inc_lead_page import SignsIncLeadPage
# from utils.report_writer import append_negative_table_header, append_negative_row

# URL = "https://signs.inc/pages/signage"

# @pytest.fixture(scope="session", autouse=True)
# def setup_negative_table():
#     append_negative_table_header()

# @pytest.mark.parametrize("name,email,phone,expected_error,field", [
#     ("", "zainab@gmail.com", "12345", "Name is required", "Name"),
#     ("Test", "!zainabcode.", "12345", "Invalid email format", "Email"),
#     ("Test", "zainab@gmail.com", "sqa", "Invalid phone number format", "Phone"),
# ])
# def test_signsinc_lead_form_negative(driver, name, email, phone, expected_error, field):
#     page = SignsIncLeadPage(driver)
#     page.open(URL)
#     page.fill_name(name)
#     page.fill_email(email)
#     page.fill_phone(phone)
#     page.fill_details("Negative test case")
#     page.submit()
#     actual_error = ""
#     status = "fail"

#     try:
#         if field == "Name":
#             error_xpath = "//input[@id='name_at_lead']/following-sibling::div[@class='input-form-error']"
#         elif field == "Email":
#             error_xpath = "//input[@id='email_at_lead']/following-sibling::div[@class='input-form-error']"
#         elif field == "Phone":
#             error_xpath = "//input[@id='phone_number_at_lead']/following-sibling::div[@class='input-form-error']"
#         else:
#             error_xpath = None

#         if error_xpath:
#             error_element = WebDriverWait(driver, 5).until(
#                 EC.visibility_of_element_located((By.XPATH, error_xpath))
#             )
#             actual_error = error_element.text.strip()
#             if expected_error.strip().lower() == actual_error.strip().lower():
#                 status = "pass"
#             else:
#                 status = "fail"
#         else:
#             actual_error = "No error selector defined"
#             status = "fail"

#     except Exception as e:
#         actual_error = f"No error shown ({str(e)})"
#         status = "fail"

#     invalid_fields = [field]
#     if field == "Name":
#         invalid_values = [name if name else "(empty)"]
#     elif field == "Email":
#         invalid_values = [email]
#     elif field == "Phone":
#         invalid_values = [phone]
#     else:
#         invalid_values = ["N/A"]

#     append_negative_row(
#         site_name="Signs Inc",
#         status=status,
#         invalid_fields=", ".join(invalid_fields),
#         invalid_values=", ".join(invalid_values),
#         expected_error=expected_error,
#         actual_error=actual_error,
#         visit_url=URL
#     )
