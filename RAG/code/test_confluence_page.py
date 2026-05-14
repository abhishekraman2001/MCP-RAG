import os
import requests
from dotenv import load_dotenv

load_dotenv()

base_url = os.getenv("CONFLUENCE_BASE_URL")
email = os.getenv("CONFLUENCE_EMAIL")
token = os.getenv("CONFLUENCE_API_TOKEN")
page_id = os.getenv("CONFLUENCE_PAGE_ID")

url = f"{base_url}/wiki/rest/api/content/{page_id}"

params = {
    "expand": "body.storage,version,space"
}

response = requests.get(
    url,
    params=params,
    auth=(email, token),
    headers={"Accept": "application/json"},
    timeout=30
)

print("Status:", response.status_code)

print("\nResponse Preview:\n")

print(response.text[:1500]) 