from core.load_data import load_products
from core.feature_engineering import enrich_all_products
from core.product_clustering import cluster_products
from core.user_features import build_user_vector
from core.cluster_matching import find_best_cluster
from core.product_ranking import rank_products
from core.explainability import generate_explanation

products = load_products()
enriched = enrich_all_products(products)
clustered, model = cluster_products(enriched)

user_profile = {
    "risk_appetite": "low",
    "investment_horizon": 12,
    "liquidity_need": "high"
}

user_vector = build_user_vector(
    risk_appetite="low",
    investment_horizon_months=12,
    liquidity_need="high"
)

best_cluster = find_best_cluster(user_vector, model)
filtered = [p for p in clustered if p["cluster_id"] == best_cluster]
ranked = rank_products(filtered, user_vector)

for p in ranked[:5]:
    p["explanation"] = generate_explanation(p, user_profile)

    print(
        p["name"],
        "| Cluster:", p["cluster_name"],
        "| Risk:", p["risk_score"],
        "| Safety:", p["capital_safety"]
    )
    print("Why:", p["explanation"])
    print("-" * 60)
