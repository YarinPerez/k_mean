# TODO List: Interactive K-Means Visualization

This list is based on the requirements in the `prd.md`.

## Project Setup
- [x] Initialize a `uv` virtual environment.
- [x] Create the basic file structure:
    - [x] `main` (or `app.py`, `index.js` etc.)
    - [x] `src/` directory for all other source code.
    - [x] `docs/` directory.
    - [x] `output/` directory.
- [x] Ensure all source files in `src/` are under 250 lines.

## Backend / Data Logic
- [x] Implement data generation for 3 clusters using a 2D isotropic Gaussian distribution.
- [x] Implement the logic to position the clusters at the vertices of an equilateral triangle to achieve the 1/3 intersection area.
- [x] Implement the K-Means algorithm (K=3) with the standard iterative process (Initialization, Assignment, Update, Convergence).
- [x] Implement the "pop" logic to regenerate a cluster with a random new mean and standard deviation.
- [x] Implement the "reset" logic to regenerate the initial data.

## Frontend / UI
- [x] Create a basic web application structure.
- [x] Implement a 2D scatter plot to visualize the data points.
- [x] Implement color-coding for the 3 different clusters.
- [x] Implement visualization of the cluster perimeters (e.g., 2-std-dev circles).
- [x] Implement highlighting of the intersection areas.
- [x] Implement UI for user to configure the number of data points per cluster (defaulting to 300).
- [x] Implement click-and-drag functionality to move clusters.
- [x] Add "Pop" and "Reset" buttons to the UI.

## Analysis and Output
- [x] Implement functionality to save the initial visualization as `output/original_generation.png`.
- [x] Implement functionality to save the visualization before a "pop" as `output/before_pop.png`.
- [x] Implement the analysis logic to compare new clusters with original clusters (distance of means, difference in std dev).
- [x] Implement functionality to display the analysis to the user in a structured table.
- [x] Implement functionality to save the analysis table to `output/analysis.md`.
- [x] Implement functionality to save the final visualization after K-Means as `output/after_pop.png`.
