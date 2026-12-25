"""Pembuatan model clustering dan utilitas ruang model."""

import numpy as np
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import NearestNeighbors
from scipy.spatial.distance import cdist


def build_kmeans(n_clusters=4, random_state=42, n_init=10):
    return KMeans(n_clusters=n_clusters, random_state=random_state, n_init=n_init)


def build_agglomerative(n_clusters=4, linkage="ward"):
    return AgglomerativeClustering(n_clusters=n_clusters, linkage=linkage)


def build_dbscan(eps, min_samples=10):
    return DBSCAN(eps=eps, min_samples=min_samples)


def build_gaussian_mixture(n_components=4, random_state=42, covariance_type="diag",
                           n_init=3, reg_covar=1e-5):
    return GaussianMixture(n_components=n_components, covariance_type=covariance_type,
                           n_init=n_init, reg_covar=reg_covar, random_state=random_state)


def estimate_eps_knee(data, min_samples=10):
    """Estimasi eps dari titik tekuk k-distance sebagaimana notebook kandidat."""
    distances = np.sort(
        NearestNeighbors(n_neighbors=min_samples).fit(data).kneighbors(data)[0][:, -1]
    )
    x = np.linspace(0, 1, len(distances))
    span = distances.max() - distances.min()
    if span == 0:
        return float(distances[0])
    y = (distances - distances.min()) / span
    return float(distances[np.argmax(x - y)])


def assign_to_nearest_centroid(X_train, labels_train, X_new):
    """Menetapkan label sampel baru ke centroid cluster terdekat."""
    X_train = np.asarray(X_train)
    labels_train = np.asarray(labels_train)
    X_new = np.asarray(X_new)
    labels = np.unique(labels_train)
    centroids = np.vstack([X_train[labels_train == lab].mean(axis=0) for lab in labels])
    distances = ((X_new[:, None, :] - centroids[None, :, :]) ** 2).sum(axis=2)
    return labels[distances.argmin(axis=1)]


def bagi_klaster(metode, P, k, seed=42):
    if metode == "kmeans":
        return KMeans(n_clusters=k, n_init=10, random_state=seed).fit_predict(P)
    if metode == "ward":
        return AgglomerativeClustering(n_clusters=k, linkage="ward").fit_predict(P)
    if metode == "single":
            return AgglomerativeClustering(n_clusters=k, linkage="single").fit_predict(P)
    if metode == "gmm":
        return GaussianMixture(n_components=k, covariance_type="diag", n_init=3,
                               reg_covar=1e-5, random_state=seed).fit_predict(P)
    if metode == "dbscan":
        return ModelDBSCAN().fit(P).labels_
    raise ValueError(f"Metode tidak dikenal: {metode}")


def tetapkan(P_latih, label_latih, P_baru):
    """Tetapkan sampel baru ke centroid terdekat dari klaster data latih."""
    kelas = np.unique(label_latih)
    centroid = np.vstack([P_latih[label_latih == c].mean(axis=0) for c in kelas])
    jarak = ((P_baru[:, None, :] - centroid[None, :, :]) ** 2).sum(axis=2)
    return kelas[jarak.argmin(axis=1)]


# ===== DBSCAN: tidak memakai k; eps dihitung ulang dari data latih tiap fold (titik tekuk k-distance) =====
MIN_SAMPLES_DB = 10   # ASUMSI: minimal 10 tetangga

def eps_knee(P, min_samples=MIN_SAMPLES_DB):
    d = np.sort(NearestNeighbors(n_neighbors=min_samples).fit(P).kneighbors(P)[0][:, -1])
    x = np.linspace(0, 1, len(d))
    y = (d - d.min()) / (d.max() - d.min())
    return float(d[np.argmax(x - y)])


class ModelDBSCAN:
    """DBSCAN dengan aturan penetapan sampel baru: ikut cluster core point terdekat bila jaraknya <= eps, selain itu noise (-1)."""
    def __init__(self, min_samples=MIN_SAMPLES_DB, faktor_eps=1.0):
        self.min_samples, self.faktor_eps = min_samples, faktor_eps

    def fit(self, P):
        self.eps_ = eps_knee(P, self.min_samples) * self.faktor_eps
        m = DBSCAN(eps=self.eps_, min_samples=self.min_samples).fit(P)
        self.labels_ = m.labels_
        self.inti_ = P[m.core_sample_indices_]
        self.label_inti_ = m.labels_[m.core_sample_indices_]
        return self

    def predict(self, P_baru):
        if len(self.inti_) == 0:
            return np.full(len(P_baru), -1)
        jarak = cdist(P_baru, self.inti_)
        j = jarak.argmin(axis=1)
        lab = self.label_inti_[j].copy()
        lab[jarak[np.arange(len(P_baru)), j] > self.eps_] = -1
        return lab


def ruang(T, npc):
    return T if npc is None else T[:, :npc]


def buat_label(metode, T, k, npc):
    return bagi_klaster(metode, ruang(T, npc), k)