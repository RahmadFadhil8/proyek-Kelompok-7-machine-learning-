# Model Comparison

## 1. Tujuan
Eksperimen ini bertujuan membandingkan hasil model dan konfigurasi clustering untuk menentukan model yang digunakan dalam evaluasi akhir.

## 2. Skenario Eksperimen
Perbandingan dilakukan terhadap:
- Model baseline K-Means.
- Model kandidat dari berbagai algoritma clustering.
- Variasi konfigurasi feature engineering.
- Konfigurasi K-Means hasil hyperparameter tuning.

## 3. Aspek Perbandingan
Model dibandingkan berdasarkan beberapa aspek:
- Silhouette Score.
- Davies-Bouldin Index.
- ARI.
- NMI.
- Stabilitas hasil clustering.
- Jumlah dan karakteristik cluster yang terbentuk.

## 4. Hasil Eksperimen
Hasil perbandingan disajikan dalam bentuk tabel dan visualisasi untuk memperlihatkan perbedaan performa setiap model dan konfigurasi.

File hasil perbandingan disimpan pada folder `results/tables/` dan visualisasi disimpan pada folder `results/figures/`.

## 5. Analisis
Analisis dilakukan dengan mempertimbangkan kualitas struktur cluster, kesesuaian dengan informasi tissue, dan konsistensi hasil pada beberapa pengujian.

## 6. Kesimpulan
Hasil perbandingan digunakan sebagai dasar dalam menentukan konfigurasi final yang akan dievaluasi lebih lanjut pada tahap final model evaluation.