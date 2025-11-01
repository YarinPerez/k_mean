import numpy as np
from sklearn.cluster import KMeans

def run_kmeans(data, n_clusters=3):
    """
    Runs the K-Means algorithm on the given data.

    Args:
        data (numpy.ndarray): The data to cluster.
        n_clusters (int): The number of clusters to form.

    Returns:
        tuple: A tuple containing:
            - numpy.ndarray: The labels of each point.
            - numpy.ndarray: The coordinates of the cluster centers.
    """
    kmeans = KMeans(n_clusters=n_clusters, random_state=0, n_init=10)
    kmeans.fit(data)
    
    return kmeans.labels_, kmeans.cluster_centers_