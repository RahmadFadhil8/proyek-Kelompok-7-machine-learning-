# Random State dan Reproducibility

- Seed utama proyek: `42`.
- Development/test split: `train_test_split(..., random_state=42, stratify=jaringan)`.
- Stratified 5-fold CV utama: `shuffle=True`, `random_state=42`.
- K-Means baseline: `random_state=42`, `n_init=10`.
- PCA: `random_state=42` (parameter dicantumkan meskipun solver dapat deterministik pada konfigurasi tertentu).
- Uji kestabilan mengulang eksperimen dengan seed berbeda sesuai notebook (misalnya seed 1–5 atau seed konfirmasi M4/M6).
- M6 menggunakan seed tuning dan seed konfirmasi yang didefinisikan pada notebook sumber.

Seed yang berbeda pada eksperimen robustness bukan kesalahan; tujuannya mengukur sensitivitas hasil terhadap pengacakan. Untuk mereproduksi satu eksperimen, gunakan seed dan konfigurasi yang tercatat di notebook tersebut.
