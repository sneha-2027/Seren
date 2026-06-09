from core.load_data import load_products
from core.feature_engineering import enrich_all_products
from core.product_clustering import cluster_products

products = load_products()
enriched = enrich_all_products(products)
clustered, model = cluster_products(enriched)

for p in clustered[:10]:
    print(
        p["name"],
        "=>",
        p["cluster_name"],
        "| Risk:", p["risk_score"],
        "| Safety:", p["capital_safety_score"]
    )

clusters = {}
for p in clustered:
    clusters.setdefault(p["cluster_name"], 0)
    clusters[p["cluster_name"]] += 1

print(clusters)
