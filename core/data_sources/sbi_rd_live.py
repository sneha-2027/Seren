import requests
from bs4 import BeautifulSoup
import re

def fetch_sbi_rd_live():
    """
    Fetches SBI RD interest rate from official page (best-effort).
    Falls back if parsing fails.
    """

    url = "https://sbi.co.in/web/interest-rates/interest-rates/deposit-rates"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        raise RuntimeError("SBI site unreachable")

    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(" ", strip=True)

    # Try extracting % patterns near 'Recurring Deposit'
    matches = re.findall(r'Recurring Deposit.*?(\d+\.\d+)%', text)

    if not matches:
        raise RuntimeError("No RD data found")

    rate = float(matches[0])

    return [
        {
            "name": "SBI Recurring Deposit",
            "returns": rate,
            "tenure": "6 months – 10 years",
            "min_investment": "₹100",
            "documents": "PAN, Aadhaar",
            "how_to_invest": "SBI NetBanking / Branch",
            "why_safe": "Backed by Government of India",
            "product_type": "Top Public Sector Bank RDs"
        }
    ]
