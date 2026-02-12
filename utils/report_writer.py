# from pathlib import Path
# from datetime import datetime
# from typing import List, Dict

# OUTPUT_DIR = Path("reports")
# OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# LEAD_MD_PATH = OUTPUT_DIR / "leadpage_status.md"
# NETWORK_REPORT_FILE = OUTPUT_DIR / "network_report.md"

# POSITIVE_HEADERS = [
#     "Site", "Status", "Name", "Email", "Record ID", "Date", "Time",
#     "Lead Page URL", "Desktop Speed", "Mobile Speed"
# ]
# NEGATIVE_HEADERS = [
#     "Site", "Status", "Invalid Fields", "Invalid Values",
#     "Expected Error", "Actual Error", "Lead Page URL"
# ]

# def init_md_report(sites_tested: List[str] = None, overview: str = None, overwrite: bool = False):
#     now = datetime.now()
#     timestamp = now.strftime("%d-%m-%Y %H:%M:%S")
#     summary_lines = []

#     if sites_tested:
#         summary_lines.append("**Sites Tested:**")
#         for site in sites_tested:
#             summary_lines.append(f"- {site}")
#         summary_lines.append("")

#     if overview:
#         summary_lines.append("**Overview:**")
#         summary_lines.append(overview)
#         summary_lines.append("")

#     mode = "w" if overwrite else "a"
#     with LEAD_MD_PATH.open(mode, encoding="utf-8") as f:
#         if overwrite or not LEAD_MD_PATH.exists():
#             f.write("# Leadpages Testing Report\n\n")

#         f.write(f"\n## Test Run – {timestamp}\n\n")
#         if summary_lines:
#             f.write("\n".join(summary_lines) + "\n\n")

#         # Airtable Records Table
#         f.write("### Airtable Records\n\n")
#         f.write("| " + " | ".join(AIRTABLE_HEADERS) + " |\n")
#         f.write("| " + " | ".join(["---"] * len(AIRTABLE_HEADERS)) + " |\n")

#         # PageSpeed Scores Table
#         f.write("\n### PageSpeed Scores\n\n")
#         f.write("| " + " | ".join(PAGESPEED_HEADERS) + " |\n")
#         f.write("| " + " | ".join(["---"] * len(PAGESPEED_HEADERS)) + " |\n")





# def append_table_description():
#     with LEAD_MD_PATH.open("a", encoding="utf-8") as f:
#         f.write("\n**Description Of Table:**\n\n")
#         f.write("- `Record ID`: Indicates whether lead data was received in Airtable.\n")
#         f.write("- `Desktop & Mobile Speed`: Page load performance scores:\n")
#         f.write("  - 🟢 90–100: Excellent performance\n")
#         f.write("  - 🟡 50–89: Needs improvement\n")
#         f.write("  - 🔴 0–49: Poor performance\n\n")

# def write_markdown_report(sections: List[Dict[str, any]]) -> None:
#     lines = ["# Network report"]
#     for section in sections:
#         lines.append(f"\n## {section['title']}\n")
#         headers = section["headers"]
#         lines.append("| " + " | ".join(headers) + " |")
#         lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
#         for row in section["rows"]:
#             lines.append("| " + " | ".join(row) + " |")
#     NETWORK_REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")



# AIRTABLE_HEADERS = ["Site", "Name", "Email", "Record ID", "Date", "Time", "Lead Page URL"]
# PAGESPEED_HEADERS = ["Site", "Desktop Speed", "Mobile Speed", "Lead Page URL"]

# def append_airtable_row(record: dict, site_name: str, visit_url: str):
#     airtable_data = record.get("airtable_data", record)
#     fields = airtable_data.get("fields", {})
#     record_id = airtable_data.get("id", "")
#     created = airtable_data.get("createdTime", "")

#     date_str, time_str = "", ""
#     if created:
#         try:
#             dt = datetime.fromisoformat(str(created).replace("Z", ""))
#             date_str = dt.strftime("%Y-%m-%d")
#             time_str = dt.strftime("%H:%M:%S")
#         except Exception:
#             pass

#     row = [
#         site_name,
#         fields.get("Name", ""),
#         fields.get("Email", ""),
#         record_id,
#         date_str,
#         time_str,
#         visit_url,
#     ]
#     with LEAD_MD_PATH.open("a", encoding="utf-8") as f:
#         f.write("| " + " | ".join(row) + " |\n")

# def append_pagespeed_row(site_name: str, visit_url: str, desktop_score: int = None, mobile_score: int = None):
#     desktop_score = str(desktop_score) if desktop_score is not None else "Timeout"
#     mobile_score = str(mobile_score) if mobile_score is not None else "Timeout"

#     row = [site_name, desktop_score, mobile_score, visit_url]
#     with LEAD_MD_PATH.open("a", encoding="utf-8") as f:
#         f.write("| " + " | ".join(row) + " |\n")






























from pathlib import Path
from datetime import datetime
from typing import List, Dict

OUTPUT_DIR = Path("reports")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LEAD_MD_PATH = OUTPUT_DIR / "leadpage_status.md"
NETWORK_REPORT_FILE = OUTPUT_DIR / "network_report.md"

# Unified headers: Airtable + PageSpeed
UNIFIED_HEADERS = [
    "Site", "Name", "Email", "Record ID", "Date", "Time",
    "Lead Page URL", "Desktop Speed", "Mobile Speed"
]

#

# def init_md_report(sites_tested: List[str] = None, overview: str = None, overwrite: bool = False):
#     now = datetime.now()
#     timestamp = now.strftime("%d-%m-%Y %H:%M:%S")
#     summary_lines = []

#     if sites_tested:
#         summary_lines.append("**Sites Tested:**")
#         for site in sites_tested:
#             summary_lines.append(f"- {site}")
#         summary_lines.append("")

#     if overview:
#         summary_lines.append("**Overview:**")
#         summary_lines.append(overview)
#         summary_lines.append("")

#     mode = "w" if overwrite else "a"
#     with LEAD_MD_PATH.open(mode, encoding="utf-8") as f:
#         if overwrite or not LEAD_MD_PATH.exists():
#             f.write("# Leadpages Testing Report\n\n")

#         f.write(f"\n## Test Run – {timestamp}\n\n")
#         if summary_lines:
#             f.write("\n".join(summary_lines) + "\n\n")

#         # Unified Table
#         f.write("### Lead Records + PageSpeed\n\n")
#         f.write("| " + " | ".join(UNIFIED_HEADERS) + " |\n")
#         f.write("| " + " | ".join(["---"] * len(UNIFIED_HEADERS)) + " |\n")  # <-- no extra blank line here

    
    
    
    
    
    
    
    
    
#     mode = "w" if overwrite else "a"
#     with LEAD_MD_PATH.open(mode, encoding="utf-8") as f:
#         ...
#         f.write("| " + " | ".join(UNIFIED_HEADERS) + " |\n")
#         f.write("| " + " | ".join(["---"] * len(UNIFIED_HEADERS)) + " |\n")

#         # Description section only once
#         f.write("\n## Description Of Table\n\n")
#         f.write("- `Record ID`: Indicates whether lead data was received in Airtable.\n")
#         f.write("- `Desktop & Mobile Speed`: Page load performance scores:\n")
#         f.write("  - 🟢 90–100: Excellent performance\n")
#         f.write("  - 🟡 50–89: Needs improvement\n")
#         f.write("  - 🔴 0–49: Poor performance\n\n")
def init_md_report(sites_tested: List[str] = None, overview: str = None, overwrite: bool = False):
    now = datetime.now()
    timestamp = now.strftime("%d-%m-%Y %H:%M:%S")
    summary_lines = []

    if sites_tested:
        summary_lines.append("**Sites Tested:**")
        for site in sites_tested:
            summary_lines.append(f"- {site}")
        summary_lines.append("")

    if overview:
        summary_lines.append("**Overview:**")
        summary_lines.append(overview)
        summary_lines.append("")

    mode = "w" if overwrite else "a"
    with LEAD_MD_PATH.open(mode, encoding="utf-8") as f:
        # Always ensure heading exists at the top
        if overwrite or not LEAD_MD_PATH.exists():
            f.write("# Leadpages Testing Report\n\n")

        f.write(f"\n## Test Run – {timestamp}\n\n")
        if summary_lines:
            f.write("\n".join(summary_lines) + "\n\n")

        # Unified Table header
        f.write("### Lead Records + PageSpeed\n\n")
        f.write("| " + " | ".join(UNIFIED_HEADERS) + " |\n")
        f.write("| " + " | ".join(["---"] * len(UNIFIED_HEADERS)) + " |\n")





def append_unified_row(record: dict, site_name: str, visit_url: str,
                       desktop_score: int = None, mobile_score: int = None):
    airtable_data = record.get("airtable_data", record)
    fields = airtable_data.get("fields", {})
    record_id = airtable_data.get("id", "")
    created = airtable_data.get("createdTime", "")

    date_str, time_str = "", ""
    if created:
        try:
            dt = datetime.fromisoformat(str(created).replace("Z", ""))
            date_str = dt.strftime("%Y-%m-%d")
            time_str = dt.strftime("%H:%M:%S")
        except Exception:
            pass

    desktop_score = str(desktop_score) if desktop_score is not None else "Timeout"
    mobile_score = str(mobile_score) if mobile_score is not None else "Timeout"

    row = [
        site_name,
        fields.get("Name", ""),
        fields.get("Email", ""),
        record_id,
        date_str,
        time_str,
        visit_url,
        desktop_score,
        mobile_score,
    ]
    with LEAD_MD_PATH.open("a", encoding="utf-8") as f:
        f.write("| " + " | ".join(row) + " |\n")  # <-- row directly follows header




def write_markdown_report(sections: List[Dict[str, any]]) -> None:
    lines = ["# Network report"]
    for section in sections:
        lines.append(f"\n## {section['title']}\n")
        headers = section["headers"]
        lines.append("| " + " | ".join(headers) + " |")
        lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
        for row in section["rows"]:
            lines.append("| " + " | ".join(row) + " |")
    NETWORK_REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")



def finalize_report():
    with LEAD_MD_PATH.open("a", encoding="utf-8") as f:
        f.write("\n## Description Of Table\n\n")
        f.write("- `Record ID`: Indicates whether lead data was received in Airtable.\n")
        f.write("- `Desktop & Mobile Speed`: Page load performance scores:\n")
        f.write("  - 🟢 90–100: Excellent performance\n")
        f.write("  - 🟡 50–89: Needs improvement\n")
        f.write("  - 🔴 0–49: Poor performance\n\n")

