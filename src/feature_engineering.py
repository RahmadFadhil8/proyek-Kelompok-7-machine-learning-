"""Fungsi pembentukan fitur ekspresi gen dan respons obat."""

import numpy as np
import pandas as pd


def build_response_features(response_matrix):
    """Membentuk fitur agregat respons obat per cell line.

    Fitur ini digunakan untuk evaluasi/interpretasi eksternal, bukan input
    clustering berbasis ekspresi gen.
    """
    n_drugs = response_matrix.notna().sum(axis=1)
    z_response = (response_matrix - response_matrix.mean()) / response_matrix.std()
    q1_by_drug = response_matrix.quantile(0.25)

    features = pd.DataFrame({
        "resp_n_obat": n_drugs,
        "resp_mean_z": z_response.mean(axis=1),
        "resp_frac_sensitif": response_matrix.lt(q1_by_drug, axis=1).sum(axis=1) / n_drugs,
    })
    return features


def build_pca_features(pca_values, index, n_components=20):
    """Membentuk DataFrame fitur PC dengan nama pc_1, pc_2, dan seterusnya."""
    values = np.asarray(pca_values)
    if values.ndim != 2 or values.shape[0] != len(index):
        raise ValueError("Dimensi PCA dan index tidak sesuai.")
    n = min(n_components, values.shape[1])
    columns = [f"pc_{i}" for i in range(1, n + 1)]
    return pd.DataFrame(values[:, :n], index=index, columns=columns)


def combine_expression_and_response(expression_features, response_features,
                                    sample_to_response_id, annotations=None):
    """Menggabungkan fitur ekspresi dengan fitur respons pada sampel yang cocok."""
    response = response_features.loc[
        response_features.index.intersection(sample_to_response_id.index)
    ].copy()
    response.index = sample_to_response_id.loc[response.index].values
    response.index.name = expression_features.index.name

    combined = expression_features.join(response, how="inner")
    if annotations is not None:
        combined = combined.join(annotations, how="left")
    return combined

def standardize_expression(expression):
    """
    Standardisasi ekspresi per gen menggunakan populasi
    (ddof=0), sehingga rata-rata mendekati 0 dan standar
    deviasi mendekati 1.
    """
    mean = expression.mean(axis=0)
    std = expression.std(axis=0, ddof=0)

    if (std == 0).any():
        raise ValueError("Terdapat gen dengan standar deviasi 0.")

    return (expression - mean) / std