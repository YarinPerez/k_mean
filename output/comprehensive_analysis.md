# Comprehensive K-Means Analysis

## K-Means Analysis Results

| K-Means Cluster Index | K-Means Centroid | K-Means Std Dev | Closest Original Cluster | Original Mean | Original Std Dev | Mean Distance | Std Dev Difference |
|-----------------------|------------------|-----------------|--------------------------|---------------|------------------|---------------|--------------------|
| 0 | (-0.69, 1.30) | 1.37 | 1 | (-0.67, 1.16) | 1.00 | 0.14 | 0.37 |
| 1 | (-5.55, -6.54) | 1.20 | 2 | (-0.67, -1.16) | 1.00 | 7.26 | 0.20 |
| 2 | (-0.61, -1.31) | 0.94 | 2 | (-0.67, -1.16) | 1.00 | 0.16 | 0.06 |

Since cluster 1 has the largest mean distance to its nearest cluster, we will assume it is the new cluster.

## Popped Cluster Analysis

| | K-Means Cluster | Popped Cluster |
|---|---|---|
| K-Means Cluster Index | 1 | N/A |
| Closest Original Cluster | 2 | 0 |
| Cluster Center | (-5.55, -6.54) | (1.34, 0.00) |
| K-Means Std Dev | 1.20 | 1.00 |
| Original Mean | (-0.67, -1.16) | (1.34, 0.00) |
| Original Std Dev | 1.00 | 1.00 |
| Mean Distance | 7.26 | 0.00 |
| Std Dev Difference | 0.20 | 0.00 |

## Cluster Point Counts

| | Before Pop | After Pop |
|---|---|---|
| Cluster 1 | 300 | 300 |
| Cluster 2 | 300 | 300 |
| Cluster 3 | 300 | 300 |

## Plots

### Original Generation

![Original Generation](original_generation.png)

### Before Pop

![Before Pop](before_pop.png)

### After Pop

![After Pop](after_pop.png)

### Popped vs New Cluster

![Popped vs New Cluster](popped_vs_new_cluster.png)

