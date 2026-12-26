"""Metrik evaluasi internal, eksternal, dan kestabilan clustering."""

import numpy as np
import pandas as pd
from itertools import combinations
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import (
    silhouette_score, davies_bouldin_score, calinski_harabasz_score,
    adjusted_rand_score, normalized_mutual_info_score,
    homogeneity_completeness_v_measure,
)


def evaluate_clusters(X, labels, reference_labels=None):
    """Menghitung metrik internal dan, jika tersedia, metrik eksternal."""
    X = np.asarray(X)
    labels = np.asarray(labels)
    valid = labels != -1
    unique = np.unique(labels[valid])
    result = {
        "jumlah_klaster": len(unique),
        "ukuran_min": int(min((labels[valid] == x).sum() for x in unique)) if len(unique) else 0,
        "ukuran_maks": int(max((labels[valid] == x).sum() for x in unique)) if len(unique) else 0,
        "silhouette": np.nan,
        "davies_bouldin": np.nan,
        "calinski_harabasz": np.nan,
    }
    if len(unique) > 1 and valid.sum() > len(unique):
        result["silhouette"] = silhouette_score(X[valid], labels[valid])
        result["davies_bouldin"] = davies_bouldin_score(X[valid], labels[valid])
        result["calinski_harabasz"] = calinski_harabasz_score(X[valid], labels[valid])

    if reference_labels is not None:
        ref = np.asarray(reference_labels)
        h, c, v = homogeneity_completeness_v_measure(ref, labels)
        result.update({
            "ARI": adjusted_rand_score(ref, labels),
            "NMI": normalized_mutual_info_score(ref, labels),
            "homogeneity": h,
            "completeness": c,
            "v_measure": v,
        })
    return result


def eta_squared(values, groups):
    data = pd.DataFrame({"value": np.asarray(values), "group": np.asarray(groups)}).dropna()
    if data.empty:
        return np.nan
    total_mean = data["value"].mean()
    sst = ((data["value"] - total_mean) ** 2).sum()
    if sst == 0:
        return 0.0
    ssb = sum(len(g) * (g["value"].mean() - total_mean) ** 2
               for _, g in data.groupby("group"))
    return ssb / sst


def omega_squared(values, groups):
    data = pd.DataFrame({"value": np.asarray(values), "group": np.asarray(groups)}).dropna()
    n, k = len(data), data["group"].nunique()
    if n <= k or k < 2:
        return np.nan
    total_mean = data["value"].mean()
    sst = ((data["value"] - total_mean) ** 2).sum()
    if sst == 0:
        return 0.0
    ssb = sum(len(g) * (g["value"].mean() - total_mean) ** 2
               for _, g in data.groupby("group"))
    msw = (sst - ssb) / (n - k)
    return max(0.0, (ssb - (k - 1) * msw) / (sst + msw))


def initialization_stability(model_factory, X, n_runs=10, seeds=None):
    """ARI antar-run untuk mengukur variasi akibat inisialisasi/random seed."""
    if seeds is None:
        seeds = list(range(n_runs))
    labels = [model_factory(seed).fit_predict(X) for seed in seeds]
    scores = [adjusted_rand_score(a, b) for a, b in combinations(labels, 2)]
    return {
        "ari_mean": float(np.mean(scores)) if scores else np.nan,
        "ari_min": float(np.min(scores)) if scores else np.nan,
        "ari_std": float(np.std(scores)) if scores else np.nan,
    }


def subsample_stability(model_factory, X, full_labels, n_repeats=10, fraction=0.8, seed=0):
    """ARI label subsampel terhadap label model yang dilatih pada seluruh data."""
    X = np.asarray(X)
    full_labels = np.asarray(full_labels)
    rng = np.random.default_rng(seed)
    scores = []
    for _ in range(n_repeats):
        indices = np.sort(rng.choice(len(X), int(fraction * len(X)), replace=False))
        predicted = model_factory().fit_predict(X[indices])
        scores.append(adjusted_rand_score(full_labels[indices], predicted))
    return float(np.mean(scores)), float(np.min(scores))


def align_cluster_labels(labels, reference):
    """Menyelaraskan nomor cluster terhadap label acuan dengan Hungarian algorithm."""
    labels = np.asarray(labels)
    reference = np.asarray(reference)
    if len(labels) != len(reference):
        raise ValueError("Panjang labels dan reference harus sama.")
    model_labels = np.unique(labels)
    reference_labels = np.unique(reference)
    contingency = np.zeros((len(model_labels), len(reference_labels)), dtype=int)
    for i, model_label in enumerate(model_labels):
        for j, ref_label in enumerate(reference_labels):
            contingency[i, j] = np.sum((labels == model_label) & (reference == ref_label))
    rows, cols = linear_sum_assignment(-contingency)
    mapping = {model_labels[i]: reference_labels[j] for i, j in zip(rows, cols)}
    return np.asarray([mapping.get(label, label) for label in labels])


def mean_sd(df, kolom, desimal=3):
    return f"{df[kolom].mean():.{desimal}f} ± {df[kolom].std():.{desimal}f}"


# ===== Penyimpanan hasil eksperimen dan evaluasi =====
from pathlib import Path
import json
import joblib


def ensure_result_dirs(project_root='.'):
    """Buat struktur direktori output proyek dan kembalikan path-nya."""
    root = Path(project_root).resolve()
    paths = {
        'figures': root / 'results' / 'figures',
        'tables': root / 'results' / 'tables',
        'evaluation': root / 'results' / 'evaluation',
        'error_analysis': root / 'results' / 'error_analysis',
        'final_model': root / 'models' / 'final_model',
        'model_config': root / 'models' / 'model_config.json',
    }
    for key, path in paths.items():
        if key != 'model_config':
            path.mkdir(parents=True, exist_ok=True)
    return paths


def save_table(data, filename, project_root='.', folder='tables', index=True):
    """Simpan DataFrame/Series ke results/{folder}/ sebagai CSV."""
    import pandas as pd
    paths = ensure_result_dirs(project_root)
    if folder not in {'tables', 'evaluation', 'error_analysis'}:
        raise ValueError('folder harus tables, evaluation, atau error_analysis.')
    path = paths[folder] / filename
    if not path.suffix:
        path = path.with_suffix('.csv')
    if isinstance(data, pd.Series):
        data = data.to_frame()
    data.to_csv(path, index=index)
    return path


def save_figure(fig, filename, project_root='.', dpi=300, bbox_inches='tight'):
    """Simpan figure Matplotlib ke results/figures/."""
    paths = ensure_result_dirs(project_root)
    path = paths['figures'] / filename
    if not path.suffix:
        path = path.with_suffix('.png')
    fig.savefig(path, dpi=dpi, bbox_inches=bbox_inches)
    return path


def save_json(data, filename='model_config.json', project_root='.'):
    """Simpan konfigurasi/metadata JSON ke models/model_config.json atau evaluation."""
    paths = ensure_result_dirs(project_root)
    path = paths['model_config'] if filename == 'model_config.json' else paths['evaluation'] / filename
    with path.open('w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2, default=str)
    return path


def save_model(model, filename, project_root='.'):
    """Simpan estimator/pipeline terlatih ke models/final_model/."""
    paths = ensure_result_dirs(project_root)
    path = paths['final_model'] / filename
    if not path.suffix:
        path = path.with_suffix('.joblib')
    joblib.dump(model, path)
    return path
