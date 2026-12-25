"""Airbnb scraper API: DataGuru Python SDK example.

Runs DataGuru's Airbnb APIs and prints the JSON they return:
  - Airbnb Hotels Search: $0.0008 per successful request ($0.80 per 1,000)
  - Airbnb Search: $0.0008 per successful request ($0.80 per 1,000)
  - Airbnb Listing Reviews: $0.0025 per successful request ($2.50 per 1,000)
  - Airbnb Property Details: $0.0025 per successful request ($2.50 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py airbnb-hotels
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def airbnb_hotels(dg):
    """Airbnb Hotels Search: Search boutique and hotel listings on Airbnb with ratings, pricing, and availability."""
    return dg.call(
        "airbnb-hotels",
        destination="Paris, France",
    )


def airbnb_search(dg):
    """Airbnb Search: Search homes and vacation rentals on Airbnb by location, dates, and guests."""
    return dg.call(
        "airbnb-search",
        query="Orlando",
    )


def airbnb_reviews(dg):
    """Airbnb Listing Reviews. Finds a URL with Airbnb Search first (both calls are billed)."""
    results = airbnb_search(dg)
    url = first_url(results, r"https://www\.airbnb\.com/rooms/\d+")
    return dg.call("airbnb-reviews", target=url)


def airbnb_details(dg):
    """Airbnb Property Details. Finds a URL with Airbnb Search first (both calls are billed)."""
    results = airbnb_search(dg)
    url = first_url(results, r"https://www\.airbnb\.com/rooms/\d+")
    return dg.call("airbnb-details", target=url)


EXAMPLES = {
    "airbnb-hotels": airbnb_hotels,
    "airbnb-search": airbnb_search,
    "airbnb-reviews": airbnb_reviews,
    "airbnb-details": airbnb_details,
}
DEFAULT = ['airbnb-hotels', 'airbnb-search', 'airbnb-reviews', 'airbnb-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
