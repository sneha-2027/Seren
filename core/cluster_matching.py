import numpy as np

def find_best_cluster(user_vector, clustering_model):
    """
    Finds nearest cluster centroid
    """
    centroids = clustering_model.cluster_centers_
    distances = np.linalg.norm(centroids - user_vector, axis=1)
    return int(distances.argmin())
