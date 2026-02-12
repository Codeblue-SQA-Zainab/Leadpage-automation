from pathlib import Path
SITES = [ 
        {"name": "Signage Inc"},
        {"name": "Signize Us"}, 
        {"name": "Signmakers.net"},
        {"name": "Signmakerz.com"},
        {"name": "Signs Inc"},
        {"name": "Signs Store"}, ]
TARGET_SITES = [
    {
        "name": "Signs Inc - Primary",
        "visit_url": "https://signsync.marke-ter.online/demo",  
        "endpoint_filter": "https://signsync.marke-ter.online/api/submit/signsinc",
        "method": "POST",
        "expected_fields": [
            "airtable_data.id",
            "airtable_data.createdTime",
            "airtable_data.fields.Name",
            "airtable_data.fields.Email",
            "airtable_data.fields.Phone",
            "airtable_data.fields.Image",
            "airtable_data.fields.Details",
            "airtable_data.fields.Acrylic Storefront",
            "airtable_data.fields.Usage Input",
            "airtable_data.fields.Created_At",
            "airtable_data.fields.status",
            "airtable_data.fields.Created_at_Alt",
            "airtable_data.fields.Time_(Creation to Mockup)",
            "airtable_data.fields.Last Modified",
            "airtable_data.fields.Lead Source",
        ],
        "report_row": [
  
            {"label": "QA Test-", "source": "airtable_data.fields.Name"},
            {"label": "Email", "source": "airtable_data.fields.Email"},
            {"label": "Record ID", "source": "airtable_data.id"},
            {"label": "Date (PKT)", "source": "airtable_data.createdTime", "type": "date"},
            {"label": "Time (PKT)", "source": "airtable_data.createdTime", "type": "time"},
            {"label": "Request URL", "source": "$request.url"},
            {"label": "Method", "source": "$request.method"},
            {"label": "Status", "source": "$response.status"},
        ],
    },
]



OUTPUT_DIR = Path("reports")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LEAD_MD_PATH = OUTPUT_DIR / "leadpage_status.md"
LEAD_HTML_PATH = OUTPUT_DIR / "leadpage_status.html"
LEAD_PDF_PATH = OUTPUT_DIR / "leadpage_status.pdf"

WKHTMLTOPDF_PATH = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
CAPTURE_HEADERS = True
