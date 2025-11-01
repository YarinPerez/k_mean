import numpy as np
from scipy.optimize import minimize_scalar

def _objective_function(distance, num_points_per_cluster, std_dev):
    """Objective function to minimize the difference between intersection and target."""
    clusters, means = _generate_clusters_for_distance(num_points_per_cluster, std_dev, distance)
    intersection_count = _count_intersection(clusters, means, std_dev)
    target_intersection = num_points_per_cluster / 3
    return abs(intersection_count - target_intersection)

def _generate_clusters_for_distance(num_points_per_cluster, std_dev, distance):
    """Generates clusters for a given distance."""
    l = distance / np.sqrt(3)
    means = [
        [l * np.sqrt(3), 0],
        [-l * np.sqrt(3) / 2, l * 3 / 2],
        [-l * np.sqrt(3) / 2, -l * 3 / 2]
    ]

    clusters = []
    for mean in means:
        covariance_matrix = [[std_dev**2, 0], [0, std_dev**2]]
        cluster = np.random.multivariate_normal(mean, covariance_matrix, num_points_per_cluster)
        clusters.append(cluster)

    return clusters, means

def _count_intersection(clusters, means, std_dev):
    """Counts the number of points in the intersection of 3 clusters."""
    intersection_count = 0
    radius_squared = (2 * std_dev)**2

    for cluster in clusters:
        for point in cluster:
            is_in_intersection = True
            for mean in means:
                distance_squared = np.sum((point - mean)**2)
                if distance_squared > radius_squared:
                    is_in_intersection = False
                    break
            if is_in_intersection:
                intersection_count += 1

    return intersection_count

def get_intersection_points(clusters, means, std_dev):
    """
    Returns the points that are in the intersection of 3 clusters.
    A point is considered in the intersection if it is within 2 * std_dev of each cluster center.

    Args:
        clusters (list): A list of 3 numpy arrays, where each array represents a cluster.
        means (list): A list of the means of the 3 clusters.
        std_dev (float): The standard deviation of the clusters.

    Returns:
        numpy.ndarray: An array of points in the intersection.
    """
    intersection_points = []
    radius_squared = (2 * std_dev)**2

    for cluster in clusters:
        for point in cluster:
            is_in_intersection = True
            for mean in means:
                distance_squared = np.sum((point - mean)**2)
                if distance_squared > radius_squared:
                    is_in_intersection = False
                    break
            if is_in_intersection:
                intersection_points.append(point)

    return np.array(intersection_points)

def generate_clusters(num_points_per_cluster=300, std_dev=1):
    """
    Generates 3 clusters of 2D data points with a specific intersection area.

    Args:
        num_points_per_cluster (int): The number of data points for each cluster.
        std_dev (float): The standard deviation of the clusters.

    Returns:
        tuple: A tuple containing:
            - list: A list of 3 numpy arrays, where each array represents a cluster.
            - list: A list of the means of the 3 clusters.
    """
    # Find the optimal distance to achieve the target intersection
    result = minimize_scalar(
        _objective_function, 
        bounds=(0, std_dev * 4), # Search for a distance up to 4 standard deviations
        args=(num_points_per_cluster, std_dev),
        method='bounded'
    )

    optimal_distance = result.x

    # Generate the final clusters with the optimal distance
    clusters, means = _generate_clusters_for_distance(num_points_per_cluster, std_dev, optimal_distance)

    return clusters, means

def pop_cluster(clusters, cluster_index, num_points_per_cluster):
    """
    Regenerates a specific cluster with a new random mean and standard deviation.

    Args:
        clusters (list): The current list of clusters.
        cluster_index (int): The index of the cluster to pop.
        num_points_per_cluster (int): The number of data points for the cluster.

    Returns:
        tuple: A tuple containing:
            - list: The updated list of clusters.
            - numpy.ndarray: The new mean of the popped cluster.
            - float: The new standard deviation of the popped cluster.
    """
    # Generate a new random mean within a reasonable range
    new_mean = np.random.uniform(low=-10, high=10, size=2)
    # Generate a new random standard deviation
    new_std_dev = np.random.uniform(low=0.5, high=2.0)

    new_covariance_matrix = [[new_std_dev**2, 0], [0, new_std_dev**2]]
    new_cluster_data = np.random.multivariate_normal(new_mean, new_covariance_matrix, num_points_per_cluster)

    clusters[cluster_index] = new_cluster_data

    return clusters, new_mean, new_std_dev

def reset_clusters(num_points_per_cluster=300, std_dev=1):
    """
    Regenerates the initial data clusters.

    Args:
        num_points_per_cluster (int): The number of data points for each cluster.
        std_dev (float): The standard deviation of the clusters.

    Returns:
        tuple: A tuple containing:
            - list: A list of 3 numpy arrays, where each array represents a cluster.
            - list: A list of the means of the 3 clusters.
    """
    return generate_clusters(num_points_per_cluster, std_dev)

def move_cluster(clusters, cluster_index, new_mean, original_means):
    """
    Moves a specific cluster to a new mean while preserving its internal structure.

    Args:
        clusters (list): The current list of clusters.
        cluster_index (int): The index of the cluster to move.
        new_mean (numpy.ndarray): The new mean coordinates for the cluster.
        original_means (list): The list of current means of all clusters.

    Returns:
        tuple: A tuple containing:
            - list: The updated list of clusters.
            - list: The updated list of means.
    """
    current_cluster_data = clusters[cluster_index]
    current_mean = np.mean(current_cluster_data, axis=0)
    shift_vector = new_mean - current_mean

    # Apply the shift to all points in the cluster
    clusters[cluster_index] = current_cluster_data + shift_vector
    original_means[cluster_index] = new_mean

    return clusters, original_means