import numpy as np
from sklearn.cluster import KMeans

# -------------------------
# Cluster Labels (Human-readable)
# -------------------------

CLUSTER_LABELS = {
    0: "Capital Preservation",
    1: "Stable Income",
    2: "Growth-Oriented Debt"
}

# -------------------------
# Clustering Logic
# -------------------------

def cluster_products(products: list[dict], n_clusters: int = 3):
    """
    Performs K-Means clustering on products
    """
    X = np.array([p["ml_vector"] for p in products])

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)

    for product, label in zip(products, labels):
        product["cluster_id"] = int(label)
        product["cluster_name"] = CLUSTER_LABELS.get(label, "Unknown")

    return products, model
