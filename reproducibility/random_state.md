# Random State dan Reproducibility

## Seed utama

- Seed utama proyek: `42`.
- Pembagian development dan locked test menggunakan `train_test_split`
  dengan `random_state=42` dan stratifikasi berdasarkan label jaringan.
- Stratified 5-fold cross-validation menggunakan `shuffle=True` dan
  `random_state=42`.
- K-Means baseline menggunakan `random_state=42` dan `n_init=10`.
- PCA dan proses lain yang menerima parameter random state mengikuti nilai
  yang ditetapkan pada notebook terkait.

## Milestone 6

Konfigurasi M6 yang tersimpan mencatat:
- `seed = 42`
- `seed_tuning = 42`
- `seeds_konfirmasi = [7, 13, 21]`

Konfigurasi lengkap dapat dilihat di
`reproducibility/m6_konfigurasi_eksperimen.json`.

## Catatan

Seed yang berbeda pada eksperimen konfirmasi atau robustness memang digunakan
untuk memeriksa sensitivitas hasil terhadap pengacakan. Untuk mereproduksi
eksperimen tertentu, gunakan seed, pembagian data, parameter, dan versi paket
yang tercatat pada konfigurasi serta notebook eksperimen tersebut.

Jangan menggunakan locked test set untuk tuning atau pemilihan model.
