import requests
import logging

logger = logging.getLogger(__name__)
BASE_URL = "https://services.ecourts.gov.in/ecourtindia_v6/"

HEADERS = {
    "User-Agent": "Mozilla/5.0 CourtFetcherBot"
}

# Fetch Case Details
def fetch_case(case_type, case_number, year,
               state_code="7", dist_code="1", court_code="1"):
    """
    Delhi District Court (Tis Hazari default)
    """
    payload = {
        "state_code": state_code,
        "dist_code": dist_code,
        "court_code": court_code,
        "case_type": case_type,
        "case_number": case_number,
        "case_year": year
    }

    try:
        r = requests.post(BASE_URL, params={"p": "casestatus"},
                          data=payload, headers=HEADERS, timeout=20)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        logger.exception("Case fetch failed")
        return {"success": False, "error": str(e)}

    parsed = {
        "parties": data.get("parties"),
        "filing_date": data.get("filing_date"),
        "next_hearing_date": data.get("next_hearing_date"),
        "status": data.get("case_status"),
        "judgment_urls": []
    }

    if "judgments" in data:
        parsed["judgment_urls"] = [
            j.get("url") for j in data["judgments"] if "url" in j
        ]

    return {"success": True, "raw_response": r.text, "parsed": parsed}


# Fetch Cause List
def fetch_causelist(date, state_code="7", dist_code="1", court_code="1"):
    payload = {
        "state_code": state_code,
        "dist_code": dist_code,
        "court_code": court_code,
        "date": date  # format DD-MM-YYYY
    }

    try:
        r = requests.post(BASE_URL, params={"p": "causelist"},
                          data=payload, headers=HEADERS, timeout=20)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        logger.exception("Cause list fetch failed")
        return {"success": False, "error": str(e)}

    return {"success": True, "raw_response": r.text, "parsed": data}
