# Interactive K-Means Visualization

## For a detailed analysis of the K-Means clustering results, including comparisons and plots, please refer to the [Comprehensive Analysis Report](output/comprehensive_analysis.md).

## Description
This project provides an interactive Python command-line application with a Matplotlib UI to visualize the K-Means clustering algorithm. It demonstrates how K-Means behaves with intersecting clusters and allows users to observe the impact of user-driven data modifications on clustering outcomes. The tool is designed for educational and analytical purposes to provide a deeper intuition for the K-Means algorithm.

## Features

### Initial Data Generation and Visualization
- Generates three distinct 2D data clusters using a multivariate normal (Gaussian) distribution.
- Each cluster has a user-configurable number of data points (defaulting to 300) and a fixed standard deviation.
- Clusters are positioned to ensure their common intersection area is approximately one-third of a single cluster's area.
- Displays data points on a 2D scatter plot with unique colors for each cluster.
- Visualizes cluster perimeters (2 standard deviation circles) and highlights intersection areas.
- Saves the initial visualization as `output/original_generation.png`.

### User Interaction (Matplotlib UI)
- **Cluster Selection & Movement:** Users can select a cluster by clicking its mean circle. The selected cluster can then be dragged to a new location. All associated data points move with the cluster's center, maintaining relative positions.
- **"Pop" Functionality:** After selecting a cluster, clicking the "Pop" button regenerates its data points with a new random mean and standard deviation.
- **"Reset" Functionality:** A "Reset" button allows users to revert to the initial, freshly generated data.

### K-Means Analysis
- Automatically runs the K-Means algorithm (with K=3) on the dataset after a cluster is "popped."
- Compares the new K-Means clusters with the original (pre-pop) clusters.
- Analysis includes the Euclidean distance between means and the difference in standard deviation.
- Displays analysis results to the console and saves a comprehensive report.

## Setup

### Prerequisites
- Python 3.8+
- `uv` (a fast Python package installer and resolver)

### Installation
1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd k_mean
    ```
2.  **Create and activate a `uv` virtual environment:**
    ```bash
    uv venv
    .venv\Scripts\activate  # On Windows
    source .venv/bin/activate # On macOS/Linux
    ```
3.  **Install dependencies:**
    ```bash
    uv pip install -r requirements.txt
    ```

## Usage

1.  **Run the application:**
    ```bash
    python main.py
    ```
2.  An interactive Matplotlib plot will appear. You can:
    - Click and drag a cluster's mean circle to move it.
    - Click the "Pop" button to regenerate the selected cluster's data.
    - Click the "Reset" button to revert to the initial data.

## Output Files
All generated image and analysis files are saved in the `output/` directory:
- `output/original_generation.png`: Snapshot of the initial data generation.
- `output/before_pop.png`: Snapshot of the data just before a cluster is "popped."
- `output/after_pop.png`: Snapshot of the data after K-Means is run on the modified data.
- `output/popped_vs_new_cluster.png`: A plot comparing the original popped cluster with its deduced K-Means cluster.
- `output/comprehensive_analysis.md`: A Markdown report containing detailed analysis results, including K-Means comparison, cluster point counts, and embedded plots.

## Project Structure
```
k_mean/
├── main.py
├── requirements.txt
├── README.md
├── output/
│   ├── original_generation.png
│   ├── before_pop.png
│   ├── after_pop.png
│   ├── popped_vs_new_cluster.png
│   ├── comprehensive_analysis.md
│   ├── initial_clusters.npy
│   └── after_pop_clusters.npy
├── src/
│   ├── analysis.py
│   ├── data_generator.py
│   └── k_means.py
└── docs/
    ├── prd.md
    ├── TODO.md
    ├── broad_logic/
    │   ├── broad_flow.md
    │   ├── intersecting_groups.md
    │   └── k_mean.md
    └── images/
        └── flow_diagram.png
```

## Comprehensive Analysis Report
### For a detailed analysis of the K-Means clustering results, including comparisons and plots, please refer to the [Comprehensive Analysis Report](output/comprehensive_analysis.md).

## Program Flow Diagram
![Program Flow Diagram](docs/images/flow_diagram.png)

## Code Structure
- All source code (excluding `main.py`) is located in the `src/` directory.
- Each source file in `src/` is limited to 250 lines of code.

## Technical Details
- Data clusters are generated using 2D isotropic Gaussian distributions.
- The K-Means algorithm (K=3) is implemented using `scikit-learn`.
- Matplotlib is used for interactive data visualization.