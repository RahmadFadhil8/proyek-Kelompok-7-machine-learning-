# Hyperparameter Tuning

## 1. Tujuan
Hyperparameter tuning dilakukan untuk mencari kombinasi parameter yang menghasilkan performa clustering lebih baik berdasarkan metrik evaluasi yang digunakan.

## 2. Skenario Eksperimen
Tuning dilakukan terhadap model K-Means dengan menguji beberapa kombinasi parameter.

Parameter yang diuji meliputi:
- Jumlah gen yang digunakan.
- Ambang korelasi.
- Jumlah komponen PCA.
- Jumlah cluster (K).
- Metode inisialisasi cluster.
- Jumlah inisialisasi (`n_init`).

## 3. Konfigurasi Eksperimen
Proses tuning menggunakan konfigurasi:
- Jumlah percobaan: 60 trial.
- Random seed tuning: 42.
- Algoritma: K-Means.
- Metode pencarian: pengujian kombinasi parameter sesuai ruang pencarian yang ditentukan.

## 4. Hasil Tuning
Konfigurasi terbaik yang diperoleh pada eksperimen M6:
- Jumlah gen: 2.000.
- Ambang korelasi: 0,7.
- Jumlah komponen PCA: 35.
- Jumlah cluster: 6.
- Inisialisasi: K-Means++.
- `n_init`: 25.

Konfigurasi tersebut selanjutnya dikonfirmasi menggunakan random seed 7, 13, dan 21.

## 5. Analisis
Analisis dilakukan dengan membandingkan hasil dari berbagai kombinasi parameter. Pemilihan konfigurasi tidak hanya mempertimbangkan satu metrik, tetapi juga kestabilan hasil dan karakteristik cluster yang terbentuk.

## 6. Kesimpulan
Hasil tuning digunakan untuk menentukan konfigurasi K-Means yang akan dibawa ke tahap perbandingan dan evaluasi model akhir.