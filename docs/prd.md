# Product Requirements Document: Interactive K-Means Visualization

## 1. Introduction and Objective

The objective of this project is to build an interactive Python command-line application with a Matplotlib UI that allows users to visualize the K-Means clustering algorithm. The application will focus on demonstrating how K-Means behaves with intersecting clusters and how user-driven changes to the data can affect the clustering outcome. This tool is intended for educational and analytical purposes to provide a deeper intuition for the K-Means algorithm.

## 2. Features

### 2.1. Initial Data Generation and Visualization

*   **Configuration:**
    *   The user must be able to configure the number of data points for each cluster before the initial generation. If no input is provided, a default of 300 data points per cluster will be used.
*   **Data Generation:** 
    *   On startup, the application will generate three distinct 2D data clusters using a multivariate normal (Gaussian) distribution.
    *   Each cluster will have the same user-defined number of data points and a fixed standard deviation.
    *   The clusters will be positioned such that the area of their common intersection is approximately one-third of the area of a single cluster. This will be achieved by placing the cluster means at the vertices of an equilateral triangle, with the distance between them calibrated to achieve the desired overlap.
*   **Visualization:**
    *   The generated data points will be displayed on a 2D scatter plot.
    *   Each cluster will be assigned a unique color (e.g., red, green, blue).
    *   The area of each cluster will be highlighted (e.g., with a semi-transparent colored circle).
    *   The visualization will include a visual representation of the perimeter of each cluster (e.g., a circle representing 2 standard deviations).
    *   The intersection areas of the clusters will be highlighted.
    *   A static image of this initial state will be saved as `output/original_generation.png`.

### 2.2. User Interaction

*   **Interactive Matplotlib UI:**
    *   The application will present an interactive Matplotlib plot.
    *   Users must be able to click on a cluster's mean circle to select it. The selected cluster can then be dragged to a new location on the plot. All associated data points will move along with the cluster's center, maintaining their relative positions.
*   **Controls:**
    *   The UI will feature a "Pop" button and a "Reset" button.
*   **"Pop" Functionality:**
    *   After selecting a cluster, the user can press the "Pop" button.
    *   Before the pop action, the current state of the graph will be saved as `output/before_pop.png`.
    *   "Popping" a cluster will regenerate its data points with a new, randomly chosen mean and standard deviation. The number of points in the cluster will remain the same.
*   **"Reset" Functionality:**
    *   Pressing the "Reset" button will discard all changes and regenerate the initial data clusters according to the original configuration.

### 2.3. K-Means Analysis

*   **Algorithm Execution:**
    *   After a cluster is "popped," the K-Means algorithm (with K=3) will be automatically run on the entire dataset.
*   **Analysis and Comparison:**
    *   The application will compare the three new clusters found by K-Means with the three original (pre-pop) clusters.
    *   The analysis will be presented to the user as a structured table and also saved to a file named `output/analysis.md`.
    *   The table will include:
        *   For each new cluster: The Euclidean distance between its mean and the mean of the closest original cluster.
        *   For each new cluster: The difference in standard deviation compared to the original clusters.
    *   It should be noted that the "popped" group may not be cleanly identified as a single cluster by the algorithm.
*   **Final Visualization:**
    *   The final state of the graph, showing the new cluster assignments found by K-Means, will be displayed.
    *   This final visualization will be saved as `output/after_pop.png`.

## 3. Technical and Algorithmic Details

### 3.1. Development Environment
*   The project will be developed using a `uv` virtual environment.

### 3.2. Codebase and File Structure
*   All source code, with the exception of the main entry point file, must be placed in a `src/` directory.
*   Each source file within the `src/` directory is required to be under 250 lines of code.

### 3.3. Data Generation

*   Clusters will be generated using a 2D isotropic Gaussian distribution, defined by a mean (μ) and a standard deviation (σ).
*   The positioning of the three clusters to achieve the 1/3 intersection area will be done by placing their means at the vertices of an equilateral triangle. The side length of this triangle will be determined numerically or approximated to ensure the correct level of overlap.

### 3.4. K-Means Algorithm

The implementation of K-Means will follow the standard iterative process:

1.  **Initialization:** Randomly select 3 data points as initial centroids.
2.  **Assignment Step:** Assign each data point to the nearest centroid based on Euclidean distance.
3.  **Update Step:** Recalculate the centroid of each cluster as the mean of all points assigned to it.
4.  **Convergence:** Repeat the Assignment and Update steps until the centroids no longer move significantly or a maximum number of iterations is reached.
