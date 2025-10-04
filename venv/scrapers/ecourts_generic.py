from bs4 import BeautifulSoup
import logging
import requests
from urllib.parse import urljoin

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

HEADERS = {
    "User-Agent": "CourtFetcherBot/1.0"
}

def fetch_url(url, method="GET", params=None, data=None, timeout=15):
    try:
        if method == "GET":
            r = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
        else:
            r = requests.post(url, data=data, headers=HEADERS, timeout=timeout)
        r.raise_for_status()
        return {"success": True, "text": r.text, "url": r.url}
    except Exception as e:
        logger.exception("fetch_url failed")
        return {"success": False, "error": str(e)}

def parse_pdf_links_from_html(html_text, base_url=None):
    soup = BeautifulSoup(html_text, "lxml")
    pdfs = []
    for a in soup.select("a"):
        href = a.get("href", "")
        if href.lower().endswith(".pdf"):
            if base_url:
                href = urljoin(base_url, href)
            pdfs.append(href)
    return pdfs
