# import os
# import time
# import pytest
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# from pages.signage_inc_lead_page import SignageIncLeadPage
# from utils.report_writer import append_negative_table_header, append_negative_row

# URL = "https://signage.inc/pages/signage-info"
# @pytest.fixture(scope="session", autouse=True)
# def setup_negative_table():
#     append_negative_table_header()

# @pytest.mark.parametrize("name,email,phone,expected_error,field", [
#     ("", "zainabbashir@gmail.com", "870879809", "Name is required", "Name"),
#     ("Test", "!hello.", "870879809", "Invalid email format", "Email"),
#     ("Test", "zainabbashir@gmail.com", "abcd", "Phone must be numeric", "Phone"),
# ])
# def test_lead_form_negative(driver, name, email, phone, expected_error, field):
#     page = SignageIncLeadPage(driver)
#     page.open(URL)
#     page.fill_name(name)
#     page.fill_email(email)
#     page.fill_phone(phone)
#     page.fill_details("Negative test case")
#     page.submit()

#     WebDriverWait(driver, 5).until(
#         EC.presence_of_element_located((By.CSS_SELECTOR, ".input-form-error"))
#     )
#     error_elements = driver.find_elements(By.CSS_SELECTOR, ".input-form-error")
#     all_errors = [el.text.strip() for el in error_elements if el.text.strip()]

#     field_error = next((msg for msg in all_errors if expected_error in msg), None)
#     actual_error = field_error if field_error else "No error shown"
#     status = "pass" if expected_error in actual_error else "fail"
#     invalid_fields = [field]
#     invalid_values = []
#     if field == "Name":
#         invalid_values.append(name if name else "(empty)")
#     elif field == "Email":
#         invalid_values.append(email)
#     elif field == "Phone":
#         invalid_values.append(phone)

#     append_negative_row(
#         site_name="Signage Inc",
#         status=status,
#         invalid_fields=", ".join(invalid_fields),
#         invalid_values=", ".join(invalid_values),
#         expected_error=expected_error,
#         actual_error=actual_error,
#         visit_url=URL
#     )
