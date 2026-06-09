from sklearn.metrics import silhouette_score
from sklearn.cluster import KMeans

def find_best_k(vectors, k_range=range(2, 8)):
    best_k = None
    best_score = -1

    for k in k_range:
        model = KMeans(n_clusters=k, random_state=42)
        labels = model.fit_predict(vectors)
        score = silhouette_score(vectors, labels)

        print(f"K={k} | Silhouette Score={score:.3f}")

        if score > best_score:
            best_score = score
            best_k = k

    return best_k
