import numpy as np

def calculate_cluster_std_dev(cluster_data):
    """
    Calculates the standard deviation of a cluster.
    Assumes a 2D cluster.
    """
    if len(cluster_data) == 0:
        return 0.0
    return np.std(cluster_data)

def perform_analysis(original_clusters_data, original_means, original_std_dev, kmeans_labels, kmeans_centroids):
    """
    Performs analysis comparing new K-Means clusters with original clusters.

    Args:
        original_clusters_data (list): List of numpy arrays, original cluster data.
        original_means (list): List of numpy arrays, original cluster means.
        original_std_dev (float): Original standard deviation of clusters.
        kmeans_labels (numpy.ndarray): Labels assigned by K-Means.
        kmeans_centroids (numpy.ndarray): Centroids found by K-Means.

    Returns:
        list: A list of dictionaries, each containing analysis results for a K-Means cluster.
    """
    analysis_results = []
    
    # Reconstruct K-Means clusters from labels and original data
    all_original_points = np.vstack(original_clusters_data)
    kmeans_clusters_data = []
    for i in range(len(kmeans_centroids)):
        kmeans_clusters_data.append(all_original_points[kmeans_labels == i])

    for i, kmeans_centroid in enumerate(kmeans_centroids):
        # Find the closest original cluster mean to this K-Means centroid
        distances_to_original_means = [np.linalg.norm(kmeans_centroid - original_mean) for original_mean in original_means]
        closest_original_cluster_index = np.argmin(distances_to_original_means)
        closest_original_mean = original_means[closest_original_cluster_index]

        # Calculate distance between means
        mean_distance = np.linalg.norm(kmeans_centroid - closest_original_mean)

        # Calculate standard deviation of the K-Means cluster
        kmeans_cluster_std_dev = calculate_cluster_std_dev(kmeans_clusters_data[i])

        # Calculate difference in standard deviation
        std_dev_difference = abs(kmeans_cluster_std_dev - original_std_dev)

        analysis_results.append({
            'kmeans_cluster_index': i,
            'kmeans_centroid': kmeans_centroid.tolist(),
            'kmeans_std_dev': kmeans_cluster_std_dev,
            'closest_original_cluster_index': closest_original_cluster_index,
            'closest_original_mean': closest_original_mean,
            'original_std_dev': original_std_dev,
            'mean_distance': mean_distance,
            'std_dev_difference': std_dev_difference
        })

    return analysis_results
