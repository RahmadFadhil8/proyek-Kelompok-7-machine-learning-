"""Fungsi pemuatan dan preprocessing data CCLE/GDSC."""

from pathlib import Path
import re
import numpy as np
import pandas as pd

H = "HAEMATOPOIETIC_AND_LYMPHOID_TISSUE"
# Jaringan GDSC -> jaringan CCLE yang masuk akal. Dipakai hanya untuk menyelesaikan kunci ambigu
# dan menandai pasangan yang janggal.
KOMPAT = {
    "aero_dig_tract": {"UPPER_AERODIGESTIVE_TRACT", "OESOPHAGUS", "SALIVARY_GLAND"},
    "bone": {"BONE", "SOFT_TISSUE"}, "breast": {"BREAST"},
    "digestive_system": {"STOMACH", "LIVER", "BILIARY_TRACT", "SMALL_INTESTINE", "PANCREAS", "LARGE_INTESTINE", "OESOPHAGUS"},
    "kidney": {"KIDNEY"}, "large_intestine": {"LARGE_INTESTINE"},
    "leukemia": {H}, "lymphoma": {H}, "myeloma": {H},
    "lung": {"LUNG", "PLEURA"}, "lung_NSCLC": {"LUNG", "PLEURA"}, "lung_SCLC": {"LUNG", "PLEURA"},
    "nervous_system": {"CENTRAL_NERVOUS_SYSTEM"}, "neuroblastoma": {"AUTONOMIC_GANGLIA"},
    "pancreas": {"PANCREAS"}, "skin": {"SKIN"}, "soft_tissue": {"SOFT_TISSUE", "BONE"},
    "thyroid": {"THYROID"},
    "urogenital_system": {"OVARY", "ENDOMETRIUM", "URINARY_TRACT", "PROSTATE", "CERVIX", "KIDNEY", "SOFT_TISSUE"},
}
# Pasangan sah yang terlewat normalisasi (huruf O vs angka 0). Ditambahkan manual.
MANUAL = {"786-0": "786O_KIDNEY", "U031": "UO31_KIDNEY"}


def load_gdsc(path):
    """Membaca dataset respons obat GDSC."""
    return pd.read_csv(path)


def load_ccle(path):
    """Membaca matriks TPM CCLE dalam format sumber (gen sebagai baris)."""
    return pd.read_csv(path, sep="\t")


def load_ccle_samples(path, dtype="float32"):
    """Membaca CCLE, mengubah sampel menjadi baris dan gen menjadi kolom."""
    expr = (load_ccle(path)
            .drop(columns="transcript_ids")
            .set_index("gene_id")
            .T.astype(dtype))
    expr.index.name = "ccle_sample"
    return expr


def normalize_cell_line_name(name):
    """Normalisasi nama cell line seperti implementasi pada notebook."""
    return re.sub(r"[^A-Z0-9]", "", str(name).upper())


def merge_rare_categories(series, threshold_percent=1.0, label="OTHER", ignore=("Unknown",)):
    """Gabungkan kategori dengan proporsi di bawah ambang ke satu label."""
    proportions = series.value_counts(normalize=True) * 100
    rare = proportions[(proportions < threshold_percent) &
                       (~proportions.index.isin(ignore))].index
    return series.where(~series.isin(rare), label), list(rare)


def iqr_bounds(series, multiplier=1.5):
    """Menghasilkan batas bawah dan atas metode IQR."""
    q1, q3 = series.quantile([0.25, 0.75])
    iqr = q3 - q1
    return q1 - multiplier * iqr, q3 + multiplier * iqr


def tissue_compatible(tissue_gdsc, tissue_ccle):
    """Memeriksa kesesuaian kategori jaringan GDSC dan CCLE."""
    return tissue_gdsc in KOMPAT and tissue_ccle in KOMPAT[tissue_gdsc]


def map_cell_lines(gdsc, ccle_samples):
    """Pemetaan cell line GDSC ke sampel CCLE secara 1:1.

    Urutan: nama ternormalisasi unik, penyelesaian nama ambigu menggunakan
    kecocokan jaringan, lalu pasangan manual yang sudah ditetapkan di notebook.
    """
    cells = (gdsc.drop_duplicates("COSMIC_ID")
             [["COSMIC_ID", "CELL_LINE_NAME", "GDSC Tissue descriptor 1"]]
             .rename(columns={"GDSC Tissue descriptor 1": "tissue_gdsc"}))
    cells["key"] = cells["CELL_LINE_NAME"].map(normalize_cell_line_name)

    ccle = pd.DataFrame({"ccle_sample": list(ccle_samples)})
    ccle["key"] = ccle["ccle_sample"].str.split("_", n=1).str[0].map(normalize_cell_line_name)
    ccle["tissue_ccle"] = ccle["ccle_sample"].str.split("_", n=1).str[1]

    candidates = cells.merge(ccle, on="key")
    candidates["ambiguous"] = (
        (candidates.groupby("key")["COSMIC_ID"].transform("nunique") > 1) |
        (candidates.groupby("key")["ccle_sample"].transform("nunique") > 1)
    )
    candidates["tissue_match"] = [
        tissue_compatible(a, b)
        for a, b in zip(candidates["tissue_gdsc"], candidates["tissue_ccle"])
    ]

    unique = candidates[~candidates["ambiguous"]].assign(method="nama_unik")
    resolved = candidates[candidates["ambiguous"] & candidates["tissue_match"]].assign(method="nama+jaringan")
    manual_rows = [
        {"COSMIC_ID": row.COSMIC_ID, "CELL_LINE_NAME": row.CELL_LINE_NAME,
         "tissue_gdsc": row.tissue_gdsc, "key": row.key,
         "ccle_sample": sample, "tissue_ccle": sample.split("_", 1)[1],
         "method": "manual"}
        for original, sample in MANUAL.items()
        for row in cells[cells["CELL_LINE_NAME"] == original].itertuples()
    ]
    manual = pd.DataFrame(manual_rows)
    mapping = (pd.concat([unique, resolved, manual], ignore_index=True)
               .drop(columns=["ambiguous", "tissue_match"], errors="ignore"))
    mapping["tissue_match"] = [
        tissue_compatible(a, b)
        for a, b in zip(mapping["tissue_gdsc"], mapping["tissue_ccle"])
    ]
    if not mapping["COSMIC_ID"].is_unique or not mapping["ccle_sample"].is_unique:
        raise ValueError("Pemetaan cell line tidak 1:1.")

    summary = {
        "kandidat": len(candidates),
        "ambigu": int(candidates["ambiguous"].sum()),
        "nama_unik": len(unique),
        "nama_jaringan": len(resolved),
        "manual": len(manual),
        "total": len(mapping),
    }
    return mapping, summary


def log_transform_expression(expression):
    """Transformasi log2(TPM + 1)."""
    return np.log2(expression + 1)


def filter_active_genes(expression, threshold_tpm=1.0, min_sample_fraction=0.10):
    """Pilih gen dengan TPM di atas ambang pada proporsi sampel minimum."""
    active_fraction = (expression > threshold_tpm).mean(axis=0)
    selected = active_fraction[active_fraction >= min_sample_fraction].index
    return expression.loc[:, selected].copy(), active_fraction


class Transformasi:
    """Filter gen aktif -> log2(TPM+1) -> pilih gen varians tertinggi -> standardisasi.
    Semua parameter dipelajari hanya dari data yang diberikan ke fit()."""
    def __init__(self, n_gen=2000, ambang=1.0, prop=0.10):
        self.n_gen, self.ambang, self.prop = n_gen, ambang, prop

    def fit(self, X_fit):
        X_fit = np.asarray(X_fit, dtype=np.float64)
        if X_fit.ndim != 2 or not np.isfinite(X_fit).all():
            raise ValueError("X_fit harus berupa matriks 2D tanpa NaN/inf.")
        aktif = np.flatnonzero((X_fit > self.ambang).mean(axis=0) >= self.prop)
        if len(aktif) == 0:
            raise ValueError("Tidak ada gen yang lolos filter gen aktif pada data latih.")
        L = np.log2(X_fit[:, aktif] + 1.0)
        varians = L.var(axis=0)
        urut = np.argsort(varians)[::-1][:min(self.n_gen, len(aktif))]
        idx = aktif[urut]
        Lt = L[:, urut]
        sd = Lt.std(axis=0, ddof=0)
        valid = sd > 1e-12
        self.idx_ = idx[valid]
        self.mean_ = Lt.mean(axis=0)[valid]
        self.scale_ = sd[valid]
        if len(self.idx_) == 0:
            raise ValueError("Tidak ada gen dengan varians positif setelah seleksi.")
        self.n_features_in_ = X_fit.shape[1]
        return self

    def transform(self, X_new):
        X_new = np.asarray(X_new, dtype=np.float64)
        if X_new.ndim != 2 or X_new.shape[1] != self.n_features_in_:
            raise ValueError("Jumlah kolom X_new tidak sesuai dengan data saat fit().")
        if not np.isfinite(X_new).all() or (X_new < 0).any():
            raise ValueError("X_new harus berisi TPM valid dan tidak negatif.")
        return (np.log2(X_new[:, self.idx_] + 1.0) - self.mean_) / self.scale_


def build_clustering_cv_inputs(gdsc, expression, mapping, sample_info,
                               min_tissue_count=10):
    """Siapkan X, metadata, dan label stratifikasi dari output preprocessing.

    expression harus berupa DataFrame gen x sampel; mapping adalah hasil
    map_cell_lines() dengan kolom method/tissue_match.
    """
    import numpy as np
    import pandas as pd
    required_map = {'COSMIC_ID', 'ccle_sample', 'tissue_ccle'}
    missing = required_map - set(mapping.columns)
    if missing:
        raise KeyError(f'Kolom mapping tidak tersedia: {sorted(missing)}')
    peta = mapping.copy()
    peta = peta.rename(columns={'method': 'metode', 'tissue_match': 'tissue_cocok'})
    if 'metode' not in peta:
        peta['metode'] = 'tidak_diketahui'
    if 'tissue_cocok' not in peta:
        peta['tissue_cocok'] = np.nan
    peta = peta.sort_values('COSMIC_ID').reset_index(drop=True)
    if not peta['COSMIC_ID'].is_unique or not peta['ccle_sample'].is_unique:
        raise ValueError('Pemetaan harus 1:1 berdasarkan COSMIC_ID dan ccle_sample.')
    X_df = expression.T.loc[peta['ccle_sample']].copy()
    X = X_df.to_numpy(dtype=np.float32)
    metadata = peta[['COSMIC_ID', 'ccle_sample', 'tissue_ccle', 'metode', 'tissue_cocok']].copy()
    info = sample_info.copy()
    if 'kolom_ccle' in info.columns:
        info = info.set_index('kolom_ccle')
    metadata = metadata.join(info[['tissue_major', 'hemato']], on='ccle_sample', validate='one_to_one')
    if metadata['tissue_ccle'].isna().any():
        raise ValueError('Ada label tissue_ccle yang kosong.')
    counts = metadata['tissue_ccle'].value_counts()
    jaringan = metadata['tissue_ccle'].where(
        metadata['tissue_ccle'].map(counts) >= min_tissue_count, 'LAINNYA'
    ).to_numpy()
    ids = peta['COSMIC_ID'].to_numpy()
    return {'X': X, 'ids': ids, 'metadata_cv': metadata,
            'jaringan': jaringan, 'peta_cv': peta}
