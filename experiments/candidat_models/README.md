# Candidate Models Experiment

## 1. Tujuan
Eksperimen ini bertujuan membandingkan beberapa algoritma clustering untuk mengetahui perbedaan karakteristik pengelompokan data ekspresi gen.

## 2. Skenario Eksperimen
Algoritma yang diuji meliputi:
- K-Means
- Agglomerative Clustering dengan metode Ward
- Agglomerative Clustering dengan metode Single Linkage
- Gaussian Mixture Model (GMM)
- Density-Based Spatial Clustering of Applications with Noise (DBSCAN)

Seluruh algoritma menggunakan data hasil preprocessing dan reduksi dimensi PCA dengan skema evaluasi yang dibuat agar hasilnya dapat dibandingkan.

## 3. Aspek Evaluasi
Perbandingan dilakukan berdasarkan:
- Silhouette Score
- Davies-Bouldin Index
- ARI
- NMI
- Jumlah cluster yang terbentuk
- Jumlah sampel yang tidak masuk ke cluster (noise), jika tersedia

## 4. Hasil Eksperimen
Hasil setiap algoritma dicatat berdasarkan metrik evaluasi yang diperoleh. Perbandingan ini digunakan untuk melihat kualitas struktur cluster dan kesesuaiannya dengan informasi tissue.

## 5. Analisis
Setiap algoritma memiliki pendekatan berbeda dalam membentuk cluster. K-Means menggunakan pusat cluster, Ward menggabungkan cluster berdasarkan peningkatan variasi, Single Linkage menggunakan jarak terdekat, GMM menggunakan distribusi probabilitas, sedangkan DBSCAN membentuk cluster berdasarkan kepadatan data.

## 6. Kesimpulan
Eksperimen ini digunakan untuk mengidentifikasi karakteristik dan keterbatasan masing-masing algoritma sebelum menentukan konfigurasi yang akan dianalisis lebih lanjut.