
import os
import time
import pytest
from pages.signmakerz_lead_page import SignMakerzLeadPage
from utils.network_logs import find_airtable_record
from utils.report_writer import init_md_report, append_unified_row
from utils.Pagespeed import fetch_pagespeed_score

URL = "https://www.signmakerz.com/pages/signmakerz-info"
ENDPOINT = "https://apibase.marke-ter.online/api/no-approval"  

@pytest.fixture
def driver():
    from utils.driver import create_chrome_driver
    drv = create_chrome_driver(headless=False)
    drv.execute_cdp_cmd("Network.enable", {})
    yield drv
    drv.quit()

def test_lead_form_submission(driver):
    page = SignMakerzLeadPage(driver)
    page.open(URL)
    page.fill_name("-SQA Test-")
    page.fill_email("zainabbashir.codeblue@gmail.com")
    page.fill_phone("870879809")
    page.fill_details("TEST")
    page.select_placements(indoor=True, outdoor=False)
    page.select_mockup_types("2D Letter Sign")
    page.select_mockup_types("Blade Sign")

    img_path = os.path.abspath("CodeBlue.png")
    if os.path.exists(img_path):
        page.upload_image(img_path)

    driver.get_log("performance")
    page.submit()
    assert page.success_visible(), "Expected 'Thank You' confirmation after submission"

    time.sleep(8) 

    record, meta = find_airtable_record(
        driver,
        endpoint_filter=ENDPOINT,
        return_meta=True,
        debug=True
    )
    assert record, "Lead record not captured"

    try:
        desktop = fetch_pagespeed_score(URL, strategy="desktop")
        mobile = fetch_pagespeed_score(URL, strategy="mobile")
    except Exception as e:
        print(f"⚠️ PageSpeed failed: {e}")
        desktop, mobile = None, None

    append_unified_row(
    record=record,
    site_name="SignMakerz",
    visit_url=URL,
    desktop_score=desktop,
    mobile_score=mobile
)
    driver.get_log("performance")
