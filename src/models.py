"""Pembuatan model clustering dan utilitas ruang model."""

import numpy as np
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.mixture import GaussianMixture
from sklearn.neighbors import NearestNeighbors
from sklearn.decomposition import PCA
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import (silhouette_score, davies_bouldin_score, calinski_harabasz_score,
                             adjusted_rand_score, normalized_mutual_info_score)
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
    span = d.max() - d.min()
    if span == 0:
        return float(d[0])
    y = (d - d.min()) / span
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

class ClusteringCVRunner:
    """Mesin 5-fold CV clustering dengan preprocessing dan PCA fit hanya pada fold latih.

    X berisi TPM mentah (sampel x gen); dev/test adalah indeks baris X.
    Label jaringan hanya digunakan untuk stratifikasi dan evaluasi eksternal.
    """
    def __init__(self, X, jaringan, dev, test, n_gen=2000, n_fold=5,
                 seed=42, n_components=50, min_samples_db=10):
        from src.data_preprocessing import Transformasi
        self.Transformasi = Transformasi
        self.X = np.asarray(X, dtype=np.float32)
        self.jaringan = np.asarray(jaringan)
        self.dev = np.asarray(dev, dtype=int)
        self.test = np.asarray(test, dtype=int)
        self.n_gen = int(n_gen)
        self.n_fold = int(n_fold)
        self.seed = int(seed)
        self.n_components = int(n_components)
        self.min_samples_db = int(min_samples_db)
        if self.X.ndim != 2 or len(self.X) != len(self.jaringan):
            raise ValueError('X harus 2D dan jumlah barisnya sama dengan jaringan.')
        if np.intersect1d(self.dev, self.test).size:
            raise ValueError('Indeks development dan test tidak boleh tumpang tindih.')
        if self.X.shape[1] < 1 or len(self.dev) <= self.n_components:
            raise ValueError('Jumlah fitur/sampel tidak cukup untuk PCA yang diminta.')
        self._cache = {}

    def prepare(self, n_gen=None, seed_lipatan=None):
        n_gen = self.n_gen if n_gen is None else int(n_gen)
        seed_lipatan = self.seed if seed_lipatan is None else int(seed_lipatan)
        key = (n_gen, seed_lipatan)
        if key in self._cache:
            return self._cache[key]
        transform_dev = self.Transformasi(n_gen=n_gen).fit(self.X[self.dev])
        Zd = transform_dev.transform(self.X[self.dev])
        n_pc = min(self.n_components, Zd.shape[1], len(Zd)-1)
        pca_dev = PCA(n_components=n_pc, random_state=self.seed).fit(Zd)
        Pd = pca_dev.transform(Zd)
        hasil = {'ref': (Zd, Pd), 'lipat': [], 'transform_dev': transform_dev,
                 'pca_dev': pca_dev}
        splitter = StratifiedKFold(n_splits=self.n_fold, shuffle=True,
                                   random_state=seed_lipatan)
        for a, b in splitter.split(self.dev, self.jaringan[self.dev]):
            tr = self.Transformasi(n_gen=n_gen).fit(self.X[self.dev[a]])
            Zt = tr.transform(self.X[self.dev[a]])
            Zv = tr.transform(self.X[self.dev[b]])
            npc = min(self.n_components, Zt.shape[1], len(Zt)-1)
            pca = PCA(n_components=npc, random_state=self.seed).fit(Zt)
            hasil['lipat'].append({'a': a, 'b': b, 'Zt': Zt, 'Zv': Zv,
                                   'Pt': pca.transform(Zt), 'Pv': pca.transform(Zv)})
        self._cache[key] = hasil
        return hasil

    def run(self, metode='kmeans', k=4, npc=20, n_gen=None, seed_lipatan=None,
            db_faktor_eps=1.0, db_min_samples=None):
        if metode not in {'kmeans', 'ward', 'single', 'gmm', 'dbscan'}:
            raise ValueError(f'Metode tidak dikenal: {metode}')
        ms = self.min_samples_db if db_min_samples is None else int(db_min_samples)
        h = self.prepare(n_gen=n_gen, seed_lipatan=seed_lipatan)
        Zd, Pd = h['ref']
        ruang_ref = Zd if npc is None else ruang(Pd, npc)
        if metode == 'dbscan':
            ref = ModelDBSCAN(ms, db_faktor_eps).fit(ruang_ref).labels_
        else:
            ref = bagi_klaster(metode, ruang_ref, k, seed=self.seed)
        rows = []
        for fold_no, L in enumerate(h['lipat'], 1):
            Tt, Tv = (L['Zt'], L['Zv']) if npc is None else (L['Pt'], L['Pv'])
            St, Sv = ruang(Tt, npc), ruang(Tv, npc)
            if metode == 'dbscan':
                model = ModelDBSCAN(ms, db_faktor_eps).fit(St)
                lv = model.predict(Sv)
            else:
                lt = bagi_klaster(metode, St, k, seed=self.seed)
                lv = tetapkan(St, lt, Sv)
            valid = lv != -1
            n_k = len(np.unique(lv[valid]))
            row = {'fold': fold_no, 'n_klaster': n_k,
                   'pct_noise': float((~valid).mean()*100),
                   'ari_ref': adjusted_rand_score(ref[L['b']], lv),
                   'ari_jaringan': adjusted_rand_score(self.jaringan[self.dev[L['b']]], lv),
                   'nmi_jaringan': normalized_mutual_info_score(self.jaringan[self.dev[L['b']]], lv),
                   'sil': np.nan, 'db': np.nan, 'ch': np.nan}
            if n_k > 1 and valid.sum() > n_k:
                row.update(sil=silhouette_score(Sv[valid], lv[valid]),
                           db=davies_bouldin_score(Sv[valid], lv[valid]),
                           ch=calinski_harabasz_score(Sv[valid], lv[valid]))
            rows.append(row)
        import pandas as pd
        return pd.DataFrame(rows)
