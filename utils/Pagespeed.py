import os
import requests
import time
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("PAGESPEED_API_KEY") 
import requests

def fetch_pagespeed_score(url: str, strategy: str = "desktop", timeout: int = 110) -> int:
    endpoint = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
    params = {"url": url, "key": API_KEY, "strategy": strategy}
    resp = requests.get(endpoint, params=params, timeout=timeout)
    if resp.status_code == 429:
        print(f"⚠️ Rate limit hit for {url} ({strategy}). Skipping.")
        return -1
    resp.raise_for_status()
    data = resp.json()
    score = data["lighthouseResult"]["categories"]["performance"]["score"]
    return int(score * 100)

def get_pagespeed_safe(url: str, retries: int = 2, delay: float = 5.0) -> tuple[str, str]:
    desktop, mobile = "", ""
    for i in range(retries + 1):
        try:
            desktop = str(fetch_pagespeed_score(url, strategy="desktop", timeout=45))
            break
        except Exception as e:
            print(f"[Retry {i}] Desktop failed: {e}")
            time.sleep(delay)
    for i in range(retries + 1):
        try:
            mobile = str(fetch_pagespeed_score(url, strategy="mobile", timeout=45))
            break
        except Exception as e:
            print(f"[Retry {i}] Mobile failed: {e}")
            time.sleep(delay)
    return desktop, mobile
