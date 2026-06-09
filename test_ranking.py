from core.load_data import load_products
from core.feature_engineering import enrich_product
from core.ranking_engine import rank_products

products = [enrich_product(p) for p in load_products()]

user = {
    "risk_appetite": "low",
    "time_horizon_months": 12
}

ranked = rank_products(products, user)

for p in ranked[:5]:
    print(p["name"], "=> Score:", p["final_score"])
