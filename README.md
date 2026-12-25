# Project B15 — Clustering Ekspresi Gen Cell Line Kanker

Repositori ini berisi pipeline pembelajaran mesin untuk mereduksi data ekspresi gen CCLE, membentuk cluster cell line kanker, lalu menginterpretasikan hasilnya menggunakan metadata jaringan dan respons obat GDSC.

## Struktur

- `data/raw/`: dataset GDSC dan CCLE.
- `notebooks/`: notebook tahap data understanding, EDA, preprocessing, baseline, kandidat, eksperimen lanjutan, tuning, perbandingan, dan evaluasi akhir.
- `src/`: fungsi reusable untuk preprocessing, seleksi/rekayasa fitur, model, evaluasi, dan visualisasi.
- `docs/`: deskripsi dataset, formulasi masalah, dan overview.
- `reproducibility/`: environment, konfigurasi eksperimen, seed, dan instruksi eksekusi.
- `models/`: konfigurasi model/artefak model.

## Menjalankan

1. Buat virtual environment dan install dependensi:
   ```bash
   python -m venv .venv
   # Windows: .venv\\Scripts\\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Pastikan dua file data ada di `data/raw/`:
   - `GDSC_DATASET.csv`
   - `CCLE_RNAseq_rsem_genes_tpm_20180929.txt.gz`
3. Buka Jupyter dari root project:
   ```bash
   jupyter lab
   ```
4. Jalankan notebook secara berurutan. Untuk milestone lanjutan, lihat `reproducibility/run_instructions.md`.

Notebook menyisipkan root project ke `sys.path`, sehingga modul di `src/` dapat diimpor dari notebook. Contoh:
```python
from src import models, evaluation, feature_selection
```

## Catatan ilmiah

Fitur clustering berasal dari ekspresi gen. Label jaringan dan `LN_IC50` hanya digunakan untuk evaluasi eksternal/analisis hilir. Test set dipertahankan sebagai locked test dan tidak boleh digunakan untuk memilih hyperparameter.
