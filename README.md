# Project B15 — Karakteristik Ekspresi Gen Berdasarkan Sampel

Project ini menerapkan unsupervised learning untuk mereduksi data ekspresi gen CCLE dan mencari pola pengelompokan (*clustering*) pada cell line kanker. Hasil cluster kemudian dianalisis menggunakan metadata jaringan asal dan respons obat dari GDSC.

## Tujuan dan batasan

- Mengelompokkan cell line berdasarkan kemiripan profil ekspresi gen.
- Menggunakan PCA untuk mereduksi dimensi sebelum clustering.
- Membandingkan beberapa pendekatan clustering dan mengevaluasi hasilnya.
- Menggunakan label jaringan untuk evaluasi eksternal dan `LN_IC50` untuk analisis hilir.
- Metadata jaringan dan respons obat **bukan** fitur input pembentukan cluster.
- Locked test set tidak digunakan untuk pemilihan model atau hyperparameter.

## Struktur proyek

```text
.
├── data/
│   ├── raw/
│   ├── processed/
│   ├── external/
│   └── README.md
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_preprocessing.ipynb
│   ├── 04_baseline_model.ipynb
│   ├── 05_candidate_models.ipynb
│   ├── 06_advanced_experiments.ipynb
│   ├── 07_hyperparameter_tuning.ipynb
│   ├── 08_model_comparison.ipynb
│   └── 09_final_model_evaluation.ipynb
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── feature_selection.py
│   ├── models.py
│   ├── evaluation.py
│   └── visualization.py
├── experiments/
│   ├── baseline/
│   │   └── README.md
│   ├── candidate_models/
│   │   └── README.md
│   ├── feature_experiments/
│   │   └── README.md
│   ├── hyperparameter_tuning/
│   │   └── README.md
│   └── model_comparison/
│       └── README.md
├── results/
│   ├── figures/
│   ├── tables/
│   ├── evaluation/
│   └── error_analysis/
├── models/
│   ├── final_model/
│   │   └── model_final.joblib
│   └── model_config.json
├── reproducibility/
├── docs/
├── requirements.txt
└── README.md
```

## Persiapan lingkungan

Disarankan menggunakan Python 3.11.5 agar mendekati lingkungan yang tercatat pada eksperimen Milestone 6.

```bash
python -m venv .venv
```

Aktifkan virtual environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

Install dependensi:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Menjalankan proyek

1. Pastikan kedua dataset tersedia di `data/raw/`. Lihat `data/README.md`.
2. Buka terminal pada direktori root proyek.
3. Jalankan Jupyter:

```bash
jupyter lab
```

4. Jalankan notebook sesuai urutan yang tercantum di `reproducibility/run_instructions.md`.
5. Jalankan setiap notebook dari awal sampai akhir agar variabel dan hasil antar-sel terbentuk dengan benar.

Beberapa eksperimen lanjutan, khususnya validasi dan tuning Optuna, membutuhkan waktu komputasi lebih lama.

## Hasil dan konfigurasi

- Tabel eksperimen disimpan di `results/tables/`.
- Grafik disimpan di `results/figures/`.
- Hasil evaluasi disimpan di `results/evaluation/`.
- Analisis kesalahan disimpan di `results/error_analysis/`.
- Konfigurasi model dan artefak model disimpan di `models/`.
- Konfigurasi eksperimen, seed, dan informasi lingkungan disimpan di `reproducibility/`.

File konfigurasi M6 yang tersedia mencatat K-Means tuned sebagai model final dengan 2.000 gen, 35 komponen PCA, dan 6 cluster. Periksa `reproducibility/m6_konfigurasi_eksperimen.json` serta `reproducibility/m6_hyperparameter_terbaik.json` untuk rincian konfigurasi tuning.

### Model final

Model final yang digunakan adalah K-Means tuned dengan konfigurasi:

- Jumlah gen: 2.000
- Filter korelasi: 0,7
- Jumlah komponen PCA: 35
- Jumlah cluster: 6
- Inisialisasi: k-means++
- n_init: 25

Artefak model tersimpan di `models/final_model/model_final.joblib`.

Konfigurasi eksperimen tuning dapat dilihat pada folder
`reproducibility/`, sedangkan hasil evaluasi model dapat dilihat
pada folder `results/`.


## Memuat model final

Model final dapat dimuat menggunakan `joblib` dari direktori utama proyek.

```python
import joblib

# Import kelas khusus yang digunakan oleh model
from src.feature_selection import SeleksiGen
from src.models import Klaster

# Memuat model final
model_final = joblib.load(
    "models/final_model/model_final.joblib"
)
```

Pastikan dependensi pada `requirements.txt` sudah diinstal
sebelum memuat model.

## Dokumentasi eksperimen

Folder `experiments/` digunakan untuk mendokumentasikan skenario, konfigurasi, hasil, analisis, dan kesimpulan dari setiap tahapan eksperimen.

Pembagian dokumentasi:
- `baseline/`: dokumentasi eksperimen model baseline K-Means.
- `candidate_models/`: dokumentasi perbandingan algoritma clustering.
- `feature_experiments/`: dokumentasi eksperimen variasi fitur dan reduksi dimensi.
- `hyperparameter_tuning/`: dokumentasi proses pencarian parameter terbaik.
- `model_comparison/`: dokumentasi perbandingan model dan konfigurasi akhir.

Setiap subfolder memiliki file `README.md` sebagai dokumentasi eksperimennya.

## Dokumentasi

- `docs/project_overview.md`: gambaran umum alur proyek.
- `docs/problem_formulation.md`: masalah, tujuan, pendekatan, dan batasan.
- `docs/dataset_description.md`: deskripsi dan peran dataset.
- `reproducibility/run_instructions.md`: petunjuk menjalankan notebook.
