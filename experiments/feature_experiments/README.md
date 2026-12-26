# Feature Experiments

## 1. Tujuan
Eksperimen fitur dilakukan untuk mengetahui pengaruh pemilihan dan pengolahan fitur ekspresi gen terhadap hasil clustering.

## 2. Skenario Eksperimen
Eksperimen mencakup beberapa variasi, yaitu:
- Variasi jumlah gen berdasarkan nilai variansi.
- Variasi seleksi fitur berdasarkan korelasi.
- Perbandingan konfigurasi fitur sebelum dan sesudah feature engineering.
- Pengujian pengaruh jumlah komponen PCA terhadap hasil clustering.

## 3. Parameter
Parameter yang digunakan mengikuti konfigurasi pada masing-masing skenario eksperimen, seperti:
- Jumlah gen terpilih.
- Ambang korelasi.
- Jumlah komponen PCA.
- Jumlah cluster.

## 4. Evaluasi
Hasil setiap variasi dibandingkan menggunakan metrik:
- Silhouette Score
- Davies-Bouldin Index
- ARI
- NMI

## 5. Analisis
Analisis dilakukan untuk mengetahui apakah perubahan jumlah gen, seleksi fitur, dan reduksi dimensi menghasilkan perubahan pada struktur serta kualitas cluster.

## 6. Kesimpulan
Hasil eksperimen digunakan sebagai dasar untuk menentukan konfigurasi fitur yang akan dipertimbangkan pada tahap hyperparameter tuning dan evaluasi model akhir.