"""Fungsi visualisasi umum untuk EDA dan hasil clustering."""

import matplotlib.pyplot as plt
import pandas as pd


def plot_numeric_distribution(series, title=None, xlabel=None, bins=30, figsize=(7, 4)):
    """Histogram sederhana untuk satu variabel numerik."""
    ax = series.dropna().plot(kind="hist", bins=bins, figsize=figsize)
    ax.set_title(title or series.name or "Distribusi")
    ax.set_xlabel(xlabel or series.name or "Nilai")
    ax.set_ylabel("Frekuensi")
    plt.tight_layout()
    return ax


def plot_cluster_sizes(labels, title="Ukuran Cluster", figsize=(7, 4)):
    """Diagram batang jumlah anggota setiap cluster."""
    counts = pd.Series(labels).value_counts().sort_index()
    ax = counts.plot(kind="bar", figsize=figsize)
    ax.set_title(title)
    ax.set_xlabel("Cluster")
    ax.set_ylabel("Jumlah sampel")
    plt.tight_layout()
    return ax


def plot_pca_clusters(pca_frame, labels, x="pc_1", y="pc_2",
                      title="Visualisasi Cluster pada Ruang PCA", figsize=(8, 6)):
    """Scatter plot dua komponen PCA yang diwarnai berdasarkan label cluster."""
    frame = pca_frame.copy()
    frame["cluster"] = labels
    ax = frame.plot.scatter(x=x, y=y, c="cluster", colormap="tab10",
                            figsize=figsize, colorbar=True)
    ax.set_title(title)
    plt.tight_layout()
    return ax
