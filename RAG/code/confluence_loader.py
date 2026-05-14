import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain_core.documents import Document

load_dotenv()

CONFLUENCE_BASE_URL = os.getenv("CONFLUENCE_BASE_URL")
CONFLUENCE_EMAIL = os.getenv("CONFLUENCE_EMAIL")
CONFLUENCE_API_TOKEN = os.getenv("CONFLUENCE_API_TOKEN")
CONFLUENCE_PAGE_ID = os.getenv("CONFLUENCE_PAGE_ID")


def clean_html(html: str) -> str:
    soup = BeautifulSoup(html or "", "html.parser")
    return soup.get_text(separator=" ", strip=True)


def load_confluence_pages(limit: int = 25):
    url = f"{CONFLUENCE_BASE_URL}/wiki/rest/api/content/{CONFLUENCE_PAGE_ID}"

    params = {
        "expand": "body.storage,version,space"
    }

    response = requests.get(
        url,
        params=params,
        auth=(CONFLUENCE_EMAIL, CONFLUENCE_API_TOKEN),
        headers={"Accept": "application/json"},
        timeout=30
    )

    response.raise_for_status()

    content = response.json()

    page_id = content.get("id")
    title = content.get("title")
    body_html = content.get("body", {}).get("storage", {}).get("value", "")
    text = clean_html(body_html)

    webui = content.get("_links", {}).get("webui", "")
    page_url = f"{CONFLUENCE_BASE_URL}/wiki{webui}"

    return [
        Document(
            page_content=text,
            metadata={
                "source_type": "confluence",
                "source_id": f"confluence:{page_id}",
                "page_id": page_id,
                "title": title,
                "url": page_url,
            }
        )
    ]