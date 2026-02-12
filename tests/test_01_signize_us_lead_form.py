import os
import time
import pytest
from pages.signize_us_lead_page import SignizeLeadPage
from utils.network_logs import find_airtable_record
from utils.report_writer import init_md_report, append_unified_row
from utils.Pagespeed import get_pagespeed_safe

URL =      "https://signize.us/pages/custom-business-sign"
ENDPOINT = "Signize"  
@pytest.fixture
def driver():
    from utils.driver import create_chrome_driver
    drv = create_chrome_driver(headless=False)
    drv.execute_cdp_cmd("Network.enable", {})
    yield drv
    drv.quit()
def test_lead_form_submission(driver):

    page = SignizeLeadPage(driver)
    page.open(URL)
    page.fill_name("-SQA Test-")
    page.fill_email("zainabbashir.codeblue@gmail.com")
    page.fill_phone("457645")
    page.fill_details("TEST")
    page.select_mockup_types("D_Blade_at_lead")
    page.select_mockup_types("Acrylic_Storefront_Sign_at_lead")
    img_path = os.path.abspath("CodeBlue.png")
    if os.path.exists(img_path):
        page.upload_image(img_path)
    driver.get_log("performance")

    driver.execute_cdp_cmd("Network.enable", {})
    driver.get_log("performance")
    page.submit()
    assert page.success_visible(), "Expected 'Thank You' confirmation"
    time.sleep(8)
    record, meta = find_airtable_record(
        driver,
        endpoint_filter=ENDPOINT,
        return_meta=True,
        debug=True
    )

    assert record, "Airtable record not captured"
    desktop, mobile = get_pagespeed_safe(URL)
    append_unified_row(
    record=record,
    site_name="Signize Us ",
    visit_url=URL,
    desktop_score=desktop,
    mobile_score=mobile
)

    driver.get_log("performance")


