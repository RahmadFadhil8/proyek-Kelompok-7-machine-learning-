# Baseline Experiment

## 1. Tujuan
Eksperimen baseline dilakukan untuk memperoleh hasil awal clustering berdasarkan data ekspresi gen CCLE. Hasil ini digunakan sebagai acuan untuk membandingkan eksperimen berikutnya.

## 2. Skenario Eksperimen
Metode yang digunakan adalah K-Means dengan representasi data hasil reduksi dimensi menggunakan Principal Component Analysis (PCA).

Konfigurasi baseline:
- Algoritma: K-Means
- Jumlah cluster (K): 4
- Jumlah komponen PCA: 20
- Jumlah gen dengan variansi tertinggi: 2.000
- Metode inisialisasi: K-Means++

## 3. Evaluasi
Evaluasi dilakukan menggunakan beberapa metrik clustering, yaitu:
- Silhouette Score
- Davies-Bouldin Index
- Adjusted Rand Index (ARI)
- Normalized Mutual Information (NMI)

ARI dan NMI digunakan untuk melihat kesesuaian hasil clustering dengan informasi label pembanding, bukan sebagai fitur dalam proses clustering.

## 4. Hasil Eksperimen
Hasil eksperimen baseline menunjukkan:
- Silhouette Score: 0,282 ± 0,023
- Davies-Bouldin Index: 1,294 ± 0,073
- ARI terhadap referensi: 0,981 ± 0,032
- ARI terhadap tissue: 0,186 ± 0,014
- NMI terhadap tissue: 0,450 ± 0,022

## 5. Kesimpulan
Eksperimen baseline digunakan sebagai titik awal untuk mengetahui karakteristik hasil clustering. Konfigurasi ini selanjutnya menjadi pembanding dalam eksperimen kandidat model, feature engineering, dan tuning parameter.