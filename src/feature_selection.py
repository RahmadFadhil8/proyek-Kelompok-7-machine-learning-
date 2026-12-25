"""Fungsi dan estimator seleksi fitur."""

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin


def select_top_variance_features(data, n_features=2000):
    """Memilih n fitur dengan variansi terbesar dari DataFrame atau array."""
    if hasattr(data, "var") and hasattr(data, "columns"):
        variances = data.var(axis=0)
        selected = variances.nlargest(n_features).index
        return data.loc[:, selected].copy(), selected
    values = np.asarray(data)
    if values.ndim != 2:
        raise ValueError("Input harus berupa matriks 2 dimensi.")
    variances = values.var(axis=0)
    indices = np.argsort(variances)[::-1][:n_features]
    return values[:, indices], indices


class PilihGenVarians(BaseEstimator, TransformerMixin):
    """Estimator sklearn untuk memilih gen bervariansi terbesar saat fit."""
    def __init__(self, n_gen=2000):
        self.n_gen = n_gen

    def fit(self, X, y=None):
        values = np.asarray(X)
        self.idx_ = np.argsort(values.var(axis=0))[::-1][:self.n_gen]
        return self

    def transform(self, X):
        return np.asarray(X)[:, self.idx_]


def select_top_variance_genes(expression, n_genes=2000):
    """
    Memilih gen dengan varians tertinggi.

    Varians dihitung dari data ekspresi yang sudah ditransformasi log,
    sebelum standardisasi.
    """
    if n_genes > expression.shape[1]:
        raise ValueError(
            f"n_genes ({n_genes}) melebihi jumlah gen tersedia "
            f"({expression.shape[1]})."
        )

    varians = expression.var(axis=0)
    gen_terpilih = varians.nlargest(n_genes).index
    expression_selected = expression.loc[:, gen_terpilih].copy()

    return expression_selected, varians, gen_terpilih
