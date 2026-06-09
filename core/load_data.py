import json
import os

def classify_category(prod_type: str) -> str:
    pt = prod_type.lower()

    # ----- FD (FIRST & STRONG) -----
    if "fixed deposit" in pt or "fds" in pt or " fd" in pt:
        return "FD"

    # ----- RD -----
    if "recurring" in pt or " rd" in pt:
        return "RD"

    # ----- BOND -----
    if "bond" in pt or "g-sec" in pt or "sgb" in pt:
        return "Bond"

    # ----- FUNDS -----
    if (
        "fund" in pt
        or "mf" in pt
        or "liquid" in pt
        or "debt" in pt
    ):
        return "Fund"

    return "Fund"


def load_products():
    base_dir = os.path.dirname(os.path.dirname(__file__))  # FinTech/
    data_path = os.path.join(base_dir, "data", "products.json")

    with open(data_path, "r", encoding="utf-8") as f:
        raw_products = json.load(f)

    all_products = []

    from core.data_sources.live_loader import load_live_products
  
    # ---- LIVE PRODUCTS (RD + FD + future sources) ----
    live_products = load_live_products()
    if live_products:
        all_products.extend(live_products)

    # ---- CURATED PRODUCTS ----
    for product_group, schemes in raw_products.items():
        category = classify_category(product_group)

        for scheme in schemes:
            scheme_copy = scheme.copy()
            scheme_copy["product_type"] = product_group
            scheme_copy["category"] = category
            all_products.append(scheme_copy)

    return all_products
