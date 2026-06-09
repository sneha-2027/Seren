from core.feature_engineering import enrich_all_products
from core.load_data import load_products
from core.cluster_validation import find_best_k
import numpy as np

products = enrich_all_products(load_products())

X = np.array([
    p["ml_vector"] for p in products
])

best_k = find_best_k(X)
print("Best K =", best_k)
