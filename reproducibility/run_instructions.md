# Run Instructions

## Persiapan

1. Jalankan terminal dari folder root `Project tugas ML`.
2. Buat dan aktifkan virtual environment.
3. Install dependensi: `pip install -r requirements.txt`.
4. Pastikan file GDSC dan CCLE tersedia di `data/raw/`.
5. Jalankan `jupyter lab` dari root project. Notebook akan mencari root project melalui folder `src` dan `data`.

## Urutan notebook

1. `01_data_understanding.ipynb`
2. `02_eda.ipynb`
3. `03_preprocessing.ipynb`
4. `04_baseline_model.ipynb`
5. `05_candidate_models.ipynb` — termasuk kandidat tambahan Single Linkage.
6. `06_advanced_experiments.ipynb` — validasi lanjutan, M3 Feature Analysis, dan M4 Advanced Model.
7. `07_hyperparameter_tuning.ipynb` — pemilihan K dan M6 Optuna tuning.
8. `08_model_comparison.ipynb` — perbandingan model dan M5 diagnostic analysis.
9. `09_final_model_evaluation.ipynb`.

## Catatan

- Jalankan setiap notebook dari atas ke bawah (Run All), jangan melompati sel setup.
- Notebook milestone M3/M4/M5/M6 menyertakan pipeline dan persiapan datanya sendiri untuk menjaga reproduksibilitas sumber milestone. Karena itu, beberapa notebook dapat membaca ulang dataset.
- Eksperimen M3/M4/M5/M6 dapat memakan waktu lama.
- M6 membutuhkan Optuna. Bila belum tersedia: `pip install optuna`.
- Jangan gunakan locked test set untuk tuning atau pemilihan model.
- Hasil CSV/plot yang dihasilkan notebook akan disimpan relatif terhadap working directory notebook/kernel.
