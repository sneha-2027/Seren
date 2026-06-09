import requests
from datetime import datetime

MFAPI_BASE = "https://api.mfapi.in/mf"

# Conservative / low-risk fund categories only
ALLOWED_KEYWORDS = [
    "liquid",
    "ultra short",
    "money market",
    "overnight",
    "short duration",
    "low duration"
]

def fetch_live_mutual_funds(limit=20):
    """
    Fetches low-risk mutual funds with latest NAV
    """
    response = requests.get(MFAPI_BASE, timeout=10)
    response.raise_for_status()

    all_funds = response.json()
    results = []

    for fund in all_funds:
        name = fund.get("schemeName", "").lower()

        if not any(k in name for k in ALLOWED_KEYWORDS):
            continue

        scheme_code = fund["schemeCode"]

        # Fetch NAV for each fund
        nav_resp = requests.get(f"{MFAPI_BASE}/{scheme_code}", timeout=10)
        nav_resp.raise_for_status()
        nav_data = nav_resp.json()

        latest = nav_data["data"][0]

        results.append({
            "name": fund["schemeName"],
            "product_type": "Mutual Fund",
            "category": "Fund",
            "returns": 6.0,  # proxy (can be improved later)
            "tenure": "Flexible",
            "tenure_months": 1,
            "min_investment": "₹500",
            "documents": "KYC, PAN",
            "how_to_invest": "AMC / MF Platform",
            "why_safe": "Low duration debt mutual fund",
            "nav": latest["nav"],
            "nav_date": latest["date"]
        })

        if len(results) >= limit:
            break

    return results
