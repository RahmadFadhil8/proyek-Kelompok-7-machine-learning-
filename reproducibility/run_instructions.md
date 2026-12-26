# Run Instructions

## 1. Persiapan

1. Buka terminal pada direktori root `Project tugas ML`.
2. Siapkan virtual environment dan install paket:

   ```bash
   python -m venv .venv

   # Windows PowerShell
   .venv\\Scripts\\Activate.ps1

   # Linux/macOS
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

3. Pastikan dataset tersedia pada `data/raw/`:
   - `GDSC_DATASET.csv`
   - `CCLE_RNAseq_rsem_genes_tpm_20180929.txt.gz`

4. Jalankan JupyterLab dari direktori root:

   ```bash
   jupyter lab
   ```

## 2. Urutan notebook

Jalankan notebook berikut secara berurutan:

1. `01_data_understanding.ipynb` — memahami struktur dan kualitas dataset.
2. `02_eda.ipynb` — exploratory data analysis.
3. `03_preprocessing.ipynb` — pencocokan sampel dan preprocessing ekspresi.
4. `04_baseline_model.ipynb` — membangun dan mengevaluasi baseline.
5. `05_candidate_models.ipynb` — membandingkan kandidat clustering, termasuk Single Linkage.
6. `06_advanced_experiments.ipynb` — eksperimen lanjutan, feature analysis/engineering, dan variasi model.
7. `07_hyperparameter_tuning.ipynb` — tuning hyperparameter menggunakan Optuna dan evaluasi terkait.
8. `08_model_comparison.ipynb` — perbandingan model dan analisis diagnostik.
9. `09_final_model_evaluation.ipynb` — evaluasi akhir dan analisis hasil model final.

## 3. Hal yang perlu diperhatikan

- Jalankan setiap notebook dari atas ke bawah; jangan melompati sel setup.
- Gunakan kernel dari virtual environment yang sudah dipasangi `requirements.txt`.
- Jalankan notebook dari direktori root proyek agar path relatif menuju `data/`, `src/`, `results/`, dan `models/` konsisten.
- Beberapa notebook dapat memuat ulang data atau menjalankan eksperimen berulang sehingga membutuhkan waktu dan memori cukup besar.
- M6 membutuhkan Optuna.
- Jangan gunakan locked test set untuk tuning atau pemilihan model.
- Hasil eksperimen akan disimpan ke subfolder `results/`, sedangkan konfigurasi dan artefak model disimpan pada `models/` atau `reproducibility/` sesuai fungsi masing-masing.
