# Project Overview

## Ringkasan

Project B15 mengeksplorasi pola ekspresi gen pada cell line kanker menggunakan reduksi dimensi dan clustering. Data ekspresi CCLE diproses menjadi fitur PCA; GDSC menyediakan metadata jaringan dan pengukuran respons obat untuk evaluasi eksternal serta analisis hilir.

## Alur proyek

1. **Data understanding dan EDA:** memahami struktur GDSC/CCLE, distribusi variabel, missing values, dan kualitas pencocokan cell line.
2. **Preprocessing:** filter gen aktif, log transform, seleksi gen varians tertinggi, standardisasi, dan PCA.
3. **Baseline dan kandidat:** K-Means, Ward, DBSCAN, dan GMM; Single Linkage ditambahkan sebagai kandidat ekstra.
4. **Evaluation design:** development/test split terstratifikasi; 5-fold CV pada development; test dipertahankan sebagai locked test.
5. **Feature analysis (M3):** analisis karakteristik fitur, rekayasa fitur, seleksi korelasi, dan eksperimen konfigurasi fitur.
6. **Advanced model (M4):** uji representasi domain-specific dan clustering dua tahap.
7. **Diagnostic analysis (M5):** diagnosis per sampel/segmen, sensitivitas K, silhouette plot, learning curve, dan robustness.
8. **Hyperparameter tuning (M6):** Optuna TPE, pencarian parameter, konfirmasi pada seed baru, dan seleksi model.
9. **Model comparison/final evaluation:** membandingkan kualitas internal, stabilitas, kesesuaian jaringan, ukuran cluster/noise, serta hasil analisis respons obat.

## Prinsip evaluasi

- Silhouette dan Davies–Bouldin: kualitas struktur internal.
- ARI konsistensi: kestabilan partisi antar-run/fold.
- ARI dan NMI terhadap jaringan: kesesuaian eksternal, bukan target training.
- Jumlah cluster dan noise: penting khususnya untuk DBSCAN.
- `LN_IC50`: analisis hilir, bukan input clustering.

## Temuan awal UTS

Pada evaluasi lanjutan UTS (K=4, 20 PC, stratified 5-fold CV), K-Means menjadi pilihan seimbang: konsistensi ARI 0,981 ± 0,032, ARI jaringan 0,186 ± 0,014, dan NMI jaringan 0,450 ± 0,022, dengan rata-rata empat cluster dan tanpa noise. DBSCAN memiliki Silhouette tertinggi (0,337 ± 0,024) dan DBI terendah (1,054 ± 0,070), tetapi rata-rata hanya dua cluster dan NMI jaringan lebih rendah (0,292 ± 0,006). Nilai ini adalah hasil tahap evaluasi UTS dan tidak boleh disamakan dengan eksperimen awal K=9 atau hasil milestone lanjutan.

## Catatan reproduksibilitas

Notebook tambahan M3–M6 dipertahankan dari sumber milestone yang diberikan. Jalankan sel secara berurutan. Beberapa eksperimen tuning/validasi dapat memerlukan waktu komputasi yang panjang dan dependensi tambahan seperti Optuna.
