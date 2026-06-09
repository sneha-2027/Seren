import re
import numpy as np

# -------------------------
# Core Risk & Liquidity Maps
# -------------------------

RISK_MAP = {
    "post office rd": 10,
    "rd": 10,
    "fixed deposit": 20,
    "fd": 20,
    "corporate fd": 35,
    "liquid": 30,
    "ultra short": 40,
    "short term debt": 50,
    "bond": 15,
    "g-sec": 15,
    "government": 15
}

LIQUIDITY_MAP = {
    "liquid": 95,
    "ultra short": 90,
    "short term debt": 70,
    "rd": 60,
    "fd": 50,
    "bond": 40
}

SAFETY_MAP = {
    "government": 95,
    "post office": 95,
    "psu": 85,
    "public sector": 85,
    "bank": 80,
    "private": 75,
    "nbfc": 65,
    "fund": 60
}

VOLATILITY_MAP = {
    "rd": 5,
    "fd": 5,
    "bond": 10,
    "liquid": 10,
    "ultra short": 15,
    "short term debt": 25,
    "fund": 30
}

FEATURE_COLUMNS = [
    "risk_score",
    "liquidity_score",
    "tenure_months",
    "return_score",
    "capital_safety",
    "lock_in_penalty",
    "volatility",
    "tax_efficient"
]

# -------------------------
# Helpers
# -------------------------

def normalize_text(text: str) -> str:
    return text.lower().strip()


def extract_tenure_months(tenure_text: str) -> int:
    text = normalize_text(tenure_text)

    range_match = re.search(r'(\d+)\s*[–\-]\s*(\d+)\s*month', text)
    if range_match:
        return int(range_match.group(2))

    year_match = re.search(r'(\d+)\s*year', text)
    if year_match:
        return int(year_match.group(1)) * 12

    month_match = re.search(r'(\d+)\s*month', text)
    if month_match:
        return int(month_match.group(1))

    if "day" in text:
        return 1

    return 12



def infer_risk(product_type: str) -> int:
    pt = product_type.lower()
    for k, v in RISK_MAP.items():
        if k in pt:
            return v
    return 40


def infer_liquidity(product_type: str) -> int:
    pt = product_type.lower()
    for k, v in LIQUIDITY_MAP.items():
        if k in pt:
            return v
    return 50


def infer_capital_safety(product_type: str) -> int:
    pt = product_type.lower()
    if "government" in pt or "g-sec" in pt or "post office" in pt:
        return 95
    if "rd" in pt or "fd" in pt:
        return 85
    if "liquid" in pt:
        return 70
    if "debt" in pt:
        return 60
    return 55


def infer_lockin_penalty(tenure_months: int) -> int:
    if tenure_months <= 3:
        return 5
    if tenure_months <= 12:
        return 15
    if tenure_months <= 36:
        return 30
    return 50


def infer_volatility(product_type: str) -> int:
    pt = product_type.lower()
    if "liquid" in pt:
        return 10
    if "ultra short" in pt:
        return 15
    if "debt" in pt:
        return 25
    if "corporate" in pt:
        return 30
    return 20


def infer_tax_efficiency(product_type: str) -> int:
    pt = product_type.lower()
    if "bond" in pt or "g-sec" in pt:
        return 70
    if "fd" in pt or "rd" in pt:
        return 30
    return 50


# -------------------------
# Feature Engineering
# -------------------------

def enrich_product(product: dict) -> dict:
    enriched = product.copy()

    tenure_months = extract_tenure_months(product["tenure"])

    enriched["risk_score"] = infer_risk(product["product_type"])
    enriched["liquidity_score"] = infer_liquidity(product["product_type"])
    enriched["capital_safety"] = infer_capital_safety(product["product_type"])
    enriched["lockin_penalty"] = infer_lockin_penalty(tenure_months)
    enriched["volatility_proxy"] = infer_volatility(product["product_type"])
    enriched["tax_efficiency"] = infer_tax_efficiency(product["product_type"])

    enriched["tenure_months"] = tenure_months
    enriched["return_score"] = product["returns"] * 10  # 6.5% → 65

    enriched["ml_vector"] = [
        enriched["risk_score"],
        enriched["liquidity_score"],
        enriched["capital_safety"],
        enriched["lockin_penalty"],
        enriched["volatility_proxy"],
        enriched["tax_efficiency"],
        enriched["return_score"],
        enriched["tenure_months"]
    ]

    return enriched

def enrich_all_products(products: list[dict]) -> list[dict]:
    if not products:
        raise ValueError("No products provided")

    return [enrich_product(p) for p in products]

def build_feature_vector(product: dict) -> list:
    """
    Converts enriched product into ML-ready vector
    """
    vector = []

    for feature in FEATURE_COLUMNS:
        value = product.get(feature, 0)

        # boolean → numeric
        if isinstance(value, bool):
            value = int(value)

        vector.append(float(value))

    return vector
