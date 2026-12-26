# Project Overview

## Ringkasan proyek

Project B15 mengkaji karakteristik ekspresi gen berdasarkan sampel cell line kanker melalui reduksi dimensi dan clustering. Data ekspresi gen CCLE menjadi sumber fitur utama. Metadata jaringan asal dan respons obat dari GDSC digunakan untuk evaluasi eksternal serta analisis hilir.

## Alur pengerjaan

1. **Data understanding dan EDA:** memeriksa struktur, distribusi, nilai hilang, dan kualitas pencocokan cell line.
2. **Preprocessing:** menyaring gen aktif, menerapkan transformasi `log2(TPM + 1)`, memilih gen bervariansi tinggi, melakukan standardisasi, dan PCA.
3. **Baseline:** membangun K-Means sebagai titik pembanding awal.
4. **Candidate models:** membandingkan K-Means, Ward, DBSCAN, Gaussian Mixture Model, dan eksperimen Single Linkage.
5. **Eksperimen lanjutan:** menganalisis variasi fitur, feature engineering/selection, dan pendekatan clustering lanjutan pada milestone terkait.
6. **Diagnostic analysis dan tuning:** mengevaluasi kualitas cluster, sensitivitas parameter, stabilitas, dan pencarian hyperparameter.
7. **Evaluasi akhir:** menilai model final pada data evaluasi yang disediakan serta menyusun profil cluster dan analisis kesalahan.

## Desain evaluasi

- Development set terdiri dari 496 sampel dan locked test set terdiri dari 125 sampel pada konfigurasi proyek.
- Development set digunakan untuk cross-validation dan pemilihan model.
- Cross-validation utama menggunakan Stratified 5-Fold dengan seed 42.
- Locked test set dipertahankan untuk evaluasi akhir dan tidak digunakan untuk tuning.
- Silhouette dan Davies–Bouldin digunakan untuk melihat struktur internal cluster.
- ARI/NMI terhadap jaringan digunakan sebagai evaluasi eksternal, bukan target pembentukan cluster.
- `LN_IC50` digunakan untuk analisis respons obat setelah clustering.

## Konfigurasi baseline dan M6

Konfigurasi baseline awal menggunakan K-Means dengan 2.000 gen, 20 komponen PCA, dan K=4. Pada konfigurasi tuning M6 yang tersimpan, model final tercatat sebagai **K-Means (tuned)** dengan 2.000 gen, korelasi 0,7, 35 komponen PCA, K=6, `k-means++`, dan `n_init=25`. Kedua konfigurasi tersebut berasal dari tahap eksperimen berbeda dan tidak boleh dianggap sebagai parameter yang sama.

## Struktur hasil

- `results/tables/`: tabel hasil eksperimen.
- `results/figures/`: visualisasi.
- `results/evaluation/`: artefak evaluasi.
- `results/error_analysis/`: hasil analisis kesalahan.
- `models/`: konfigurasi dan artefak model.
- `reproducibility/`: catatan lingkungan, seed, konfigurasi, dan instruksi eksekusi.
