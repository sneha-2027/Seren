import requests
from bs4 import BeautifulSoup
import re

def fetch_hdfc_fd_live():
    """
    Best-effort HDFC FD interest rate fetch
    """

    url = "https://www.hdfcbank.com/personal/save/deposits/fixed-deposit-interest-rate"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        raise RuntimeError("HDFC site unreachable")

    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(" ", strip=True)

    # Extract highest FD rate shown (usually senior citizen table too)
    matches = re.findall(r'(\d+\.\d+)%', text)

    if not matches:
        raise RuntimeError("No FD rates found")

    rate = max(map(float, matches))

    return [
        {
            "name": "HDFC Bank Fixed Deposit",
            "returns": rate,
            "tenure": "1 year – 5 years",
            "min_investment": "₹5,000",
            "documents": "PAN, Aadhaar",
            "how_to_invest": "HDFC NetBanking / Branch",
            "why_safe": "AAA-rated private bank",
            "product_type": "Private Bank FD"
        }
    ]
