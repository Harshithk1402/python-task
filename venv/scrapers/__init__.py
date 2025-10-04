from .ecourts_generic import highcourt_example_fetch
from .delhi_district import fetch_case as delhi_case_fetch, fetch_causelist as delhi_causelist_fetch

SCRAPER_REGISTRY = {
    "highcourt_example": highcourt_example_fetch,
    "delhi_district": delhi_case_fetch,
}

CAUSELIST_REGISTRY = {
    "delhi_district": delhi_causelist_fetch,
}
