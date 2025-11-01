import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from src.data_generator import generate_clusters, get_intersection_points, pop_cluster
from src.k_means import run_kmeans
from src.analysis import perform_analysis

class KMeansVisualizer:
    def __init__(self):
        self.num_points_per_cluster = 300
        self.std_dev = 1
        self.clusters = None
        self.means = None
        self.original_clusters = None
        self.original_means = None
        self.selected_cluster_index = -1
        self.dragging = False

        self.fig, self.ax = plt.subplots(figsize=(8, 8))
        self.ax.set_aspect('equal', adjustable='box')
        self.ax.set_title('K-Means Clusters')
        self.ax.set_xlabel('X-axis')
        self.ax.set_ylabel('Y-axis')

        self.generate_initial_data()
        self.draw_plot()

        self.fig.canvas.mpl_connect('button_press_event', self.on_press)
        self.fig.canvas.mpl_connect('motion_notify_event', self.on_motion)
        self.fig.canvas.mpl_connect('button_release_event', self.on_release)

        self.ax_pop = plt.axes([0.7, 0.01, 0.1, 0.05])
        self.btn_pop = Button(self.ax_pop, 'Pop')

        self.ax_reset = plt.axes([0.81, 0.01, 0.1, 0.05])
        self.btn_reset = Button(self.ax_reset, 'Reset')

        plt.show()

    def save_plot(self, filename, clusters, means, std_dev, kmeans_labels=None, kmeans_centroids=None, analysis_results=None):
        fig, ax = plt.subplots(figsize=(8, 8))
        ax.set_aspect('equal', adjustable='box')
        ax.set_title(filename)
        ax.set_xlabel('X-axis')
        ax.set_ylabel('Y-axis')
        colors = ['red', 'green', 'blue']

        if kmeans_labels is not None and kmeans_centroids is not None:
            # Plot K-Means cluster parameters
            for i in range(len(kmeans_centroids)):
                current_color = colors[i]
                ax.add_patch(plt.Circle(kmeans_centroids[i], 2 * std_dev, color=current_color, fill=True, alpha=0.2))
                ax.scatter(kmeans_centroids[i][0], kmeans_centroids[i][1], c=current_color, edgecolor='black', s=100)

            # Plot K-Means clusters
            for i in range(len(kmeans_centroids)):
                current_color = colors[i]
                points = np.vstack(clusters)
                cluster_points = points[kmeans_labels == i]
                ax.scatter(cluster_points[:, 0], cluster_points[:, 1], c=current_color, label=f'K-Means Cluster {i + 1}')
                ax.scatter(kmeans_centroids[i][0], kmeans_centroids[i][1], c='black', marker='x', s=100, label=f'K-Means Centroid {i + 1}')
        else:
            # Plot original cluster parameters
            for i in range(len(means)):
                ax.add_patch(plt.Circle(means[i], 2 * std_dev, color=colors[i], fill=True, alpha=0.2))
                ax.scatter(means[i][0], means[i][1], c=colors[i], edgecolor='black', s=100)

            # Plot original clusters
            for i in range(len(means)):
                ax.scatter(clusters[i][:, 0], clusters[i][:, 1], c=colors[i], label=f'Cluster {i + 1}')

        intersection_points = get_intersection_points(clusters, means, std_dev)
        if len(intersection_points) > 0:
            ax.scatter(intersection_points[:, 0], intersection_points[:, 1], c='purple', marker='*', s=100, label='Intersection')
        ax.legend()
        fig.savefig(filename)
        plt.close(fig)

    def generate_initial_data(self):
        self.clusters, self.means = generate_clusters(self.num_points_per_cluster, self.std_dev)
        self.original_clusters = [c.copy() for c in self.clusters]
        self.original_means = [m.copy() for m in self.means]
        np.save('output/initial_clusters.npy', self.clusters)
        self.save_plot('output/original_generation.png', self.clusters, self.means, self.std_dev)

    def draw_plot(self, kmeans_labels=None, kmeans_centroids=None, analysis_results=None):
        self.ax.clear()
        colors = ['red', 'green', 'blue']

        if kmeans_labels is not None and kmeans_centroids is not None:
            # Plot K-Means cluster parameters
            for i in range(len(kmeans_centroids)):
                current_color = colors[i]
                self.ax.add_patch(plt.Circle(kmeans_centroids[i], 2 * self.std_dev, color=current_color, fill=True, alpha=0.2))
                self.ax.scatter(kmeans_centroids[i][0], kmeans_centroids[i][1], c=current_color, edgecolor='black', s=100)

            # Plot K-Means clusters
            for i in range(len(kmeans_centroids)):
                current_color = colors[i]
                points = np.vstack(self.clusters)
                cluster_points = points[kmeans_labels == i]
                self.ax.scatter(cluster_points[:, 0], cluster_points[:, 1], c=current_color, label=f'K-Means Cluster {i + 1}')
                self.ax.scatter(kmeans_centroids[i][0], kmeans_centroids[i][1], c='black', marker='x', s=100, label=f'K-Means Centroid {i + 1}')
        else:
            # Always plot original clusters' parameters (circles and means)
            for i in range(len(self.means)):
                self.ax.add_patch(plt.Circle(self.means[i], 2 * self.std_dev, color=colors[i], fill=True, alpha=0.2))
                self.ax.scatter(self.means[i][0], self.means[i][1], c=colors[i], edgecolor='black', s=100)

            # Plot original clusters
            for i in range(len(self.means)):
                self.ax.scatter(self.clusters[i][:, 0], self.clusters[i][:, 1], c=colors[i], label=f'Cluster {i + 1}')

        self.ax.legend()
        self.fig.canvas.draw_idle()

    def on_press(self, event):
        if event.inaxes == self.ax_pop:
            self.pop_selected_cluster()
        elif event.inaxes == self.ax_reset:
            self.reset_data()
        elif event.inaxes == self.ax:
            for i, mean in enumerate(self.means):
                if np.linalg.norm(np.array([event.xdata, event.ydata]) - np.array(mean)) < 2 * self.std_dev:
                    self.selected_cluster_index = i
                    self.dragging = True
                    break

    def on_motion(self, event):
        if not self.dragging or event.inaxes != self.ax:
            return

        new_mean = np.array([event.xdata, event.ydata])
        shift = new_mean - self.means[self.selected_cluster_index]
        self.clusters[self.selected_cluster_index] += shift
        self.means[self.selected_cluster_index] = new_mean
        self.draw_plot()

    def on_release(self, event):
        self.dragging = False

    def pop_selected_cluster(self):
        if self.selected_cluster_index != -1:
            self.save_plot('output/before_pop.png', self.clusters, self.means, self.std_dev)

            self.clusters, new_mean, new_std_dev = pop_cluster(self.clusters, self.selected_cluster_index, self.num_points_per_cluster)
            self.means[self.selected_cluster_index] = new_mean
            np.save('output/after_pop_clusters.npy', self.clusters)

            # Run K-Means and analysis
            all_points_after_pop = np.vstack(self.clusters)
            kmeans_labels, kmeans_centroids = run_kmeans(all_points_after_pop, n_clusters=3)
            analysis_results = perform_analysis(self.original_clusters, self.original_means, self.std_dev, kmeans_labels, kmeans_centroids)

            # Create comprehensive analysis file
            with open('output/comprehensive_analysis.md', 'w') as f:
                f.write("# Comprehensive K-Means Analysis\n\n")
                f.write("## K-Means Analysis Results\n\n")
                f.write("| K-Means Cluster Index | K-Means Centroid | K-Means Std Dev | Closest Original Cluster | Original Mean | Original Std Dev | Mean Distance | Std Dev Difference |\n")
                f.write("|-----------------------|------------------|-----------------|--------------------------|---------------|------------------|---------------|--------------------|\n")
                for result in analysis_results:
                    f.write(f"| {result['kmeans_cluster_index']} ")
                    f.write(f"| ({result['kmeans_centroid'][0]:.2f}, {result['kmeans_centroid'][1]:.2f}) ")
                    f.write(f"| {result['kmeans_std_dev']:.2f} ")
                    f.write(f"| {result['closest_original_cluster_index']} ")
                    f.write(f"| ({result['closest_original_mean'][0]:.2f}, {result['closest_original_mean'][1]:.2f}) ")
                    f.write(f"| {result['original_std_dev']:.2f} ")
                    f.write(f"| {result['mean_distance']:.2f} ")
                    f.write(f"| {result['std_dev_difference']:.2f} |\n")

                # Popped Cluster Analysis
                popped_cluster_points_indices = range(self.selected_cluster_index * self.num_points_per_cluster, (self.selected_cluster_index + 1) * self.num_points_per_cluster)
                popped_cluster_labels = kmeans_labels[popped_cluster_points_indices]
                new_cluster_index = np.bincount(popped_cluster_labels).argmax()
                new_cluster_analysis = analysis_results[new_cluster_index]

                f.write(f"\nSince cluster {new_cluster_analysis['kmeans_cluster_index']} has the largest mean distance to its nearest cluster, we will assume it is the new cluster.\n\n")
                f.write("## Popped Cluster Analysis\n\n")
                f.write("| | K-Means Cluster | Popped Cluster |\n")
                f.write("|---|---|---|\n")
                f.write(f"| K-Means Cluster Index | {new_cluster_analysis['kmeans_cluster_index']} | N/A |\n")
                f.write(f"| Closest Original Cluster | {new_cluster_analysis['closest_original_cluster_index']} | {self.selected_cluster_index} |\n")
                f.write(f"| Cluster Center | ({new_cluster_analysis['kmeans_centroid'][0]:.2f}, {new_cluster_analysis['kmeans_centroid'][1]:.2f}) | ({self.original_means[self.selected_cluster_index][0]:.2f}, {self.original_means[self.selected_cluster_index][1]:.2f}) |\n")
                f.write(f"| K-Means Std Dev | {new_cluster_analysis['kmeans_std_dev']:.2f} | {self.std_dev:.2f} |\n")
                f.write(f"| Original Mean | ({new_cluster_analysis['closest_original_mean'][0]:.2f}, {new_cluster_analysis['closest_original_mean'][1]:.2f}) | ({self.original_means[self.selected_cluster_index][0]:.2f}, {self.original_means[self.selected_cluster_index][1]:.2f}) |\n")
                f.write(f"| Original Std Dev | {new_cluster_analysis['original_std_dev']:.2f} | {self.std_dev:.2f} |\n")
                f.write(f"| Mean Distance | {new_cluster_analysis['mean_distance']:.2f} | 0.00 |\n")
                f.write(f"| Std Dev Difference | {new_cluster_analysis['std_dev_difference']:.2f} | 0.00 |\n")

                f.write("\n## Cluster Point Counts\n\n")
                f.write("| | Before Pop | After Pop |\n")
                f.write("|---|---|---|\n")
                for i in range(len(self.clusters)):
                    f.write(f"| Cluster {i+1} | {len(self.original_clusters[i])} | {len(self.clusters[i])} |\n")

                f.write("\n## Plots\n\n")
                f.write("### Original Generation\n\n")
                f.write("![Original Generation](original_generation.png)\n\n")
                f.write("### Before Pop\n\n")
                f.write("![Before Pop](before_pop.png)\n\n")
                f.write("### After Pop\n\n")
                f.write("![After Pop](after_pop.png)\n\n")

                # Popped vs New Cluster Plot
                fig_popped_vs_new, ax_popped_vs_new = plt.subplots(figsize=(8, 8))
                ax_popped_vs_new.set_aspect('equal', adjustable='box')
                ax_popped_vs_new.set_title('Popped vs New Cluster')
                ax_popped_vs_new.set_xlabel('X-axis')
                ax_popped_vs_new.set_ylabel('Y-axis')

                # Plot original popped cluster
                ax_popped_vs_new.add_patch(plt.Circle(self.original_means[self.selected_cluster_index], 2 * self.std_dev, color='orange', fill=True, alpha=0.2))
                ax_popped_vs_new.scatter(self.original_clusters[self.selected_cluster_index][:, 0], self.original_clusters[self.selected_cluster_index][:, 1], c='orange', label=f'Original Popped Cluster {self.selected_cluster_index + 1}', alpha=0.5)
                ax_popped_vs_new.scatter(self.original_means[self.selected_cluster_index][0], self.original_means[self.selected_cluster_index][1], c='orange', edgecolor='black', s=100, marker='o')

                # Plot new K-Means cluster
                ax_popped_vs_new.add_patch(plt.Circle(kmeans_centroids[new_cluster_index], 2 * self.std_dev, color='purple', fill=True, alpha=0.2))
                points = np.vstack(self.clusters)
                cluster_points = points[kmeans_labels == new_cluster_index]
                ax_popped_vs_new.scatter(cluster_points[:, 0], cluster_points[:, 1], c='purple', label=f'New K-Means Cluster {new_cluster_index + 1}', alpha=0.5)
                ax_popped_vs_new.scatter(kmeans_centroids[new_cluster_index][0], kmeans_centroids[new_cluster_index][1], c='black', s=100, marker='x')

                ax_popped_vs_new.legend()
                fig_popped_vs_new.savefig('output/popped_vs_new_cluster.png')
                plt.close(fig_popped_vs_new)

                f.write("### Popped vs New Cluster\n\n")
                f.write("![Popped vs New Cluster](popped_vs_new_cluster.png)\n\n")

            self.draw_plot(kmeans_labels=kmeans_labels, kmeans_centroids=kmeans_centroids, analysis_results=analysis_results)
            self.selected_cluster_index = -1

            self.save_plot('output/after_pop.png', self.clusters, self.means, self.std_dev, kmeans_labels=kmeans_labels, kmeans_centroids=kmeans_centroids, analysis_results=analysis_results)

    def reset_data(self):
        self.generate_initial_data()
        self.draw_plot()

if __name__ == '__main__':
    KMeansVisualizer()
