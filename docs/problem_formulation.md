# Problem Formulation

## Project ID B15

**Topik:** Karakteristik Ekspresi Gen Berdasarkan Sampel (Reduksi Dimensi dan Pencarian Pola).

### Masalah

Cell line kanker dengan jenis yang sama dapat menunjukkan respons obat yang berbeda. Perbedaan tersebut diduga berkaitan dengan karakteristik ekspresi gen. Namun, data CCLE berdimensi sangat tinggi (57.820 gen untuk 1.019 cell line) dan sebagian besar gen tidak aktif, sehingga pola kemiripan antar-sampel sulit diamati secara langsung.

### Tujuan

Meringkas data ekspresi gen berdimensi tinggi menggunakan reduksi dimensi dan menemukan pola pengelompokan cell line berdasarkan kemiripan profil ekspresi gennya.

### Target keluaran

Menghasilkan cluster cell line berdasarkan kemiripan profil ekspresi gen, lalu menganalisis karakteristik cluster berdasarkan jaringan asal dan sensitivitas obat (`LN_IC50`).

### Pendekatan

Unsupervised learning. PCA digunakan untuk reduksi dimensi, sedangkan clustering membandingkan:
- K-Means sebagai baseline;
- Hierarchical/Agglomerative Clustering dengan Ward linkage;
- DBSCAN;
- Gaussian Mixture Model (GMM).

Eksperimen lanjutan menambahkan kandidat Single Linkage, feature analysis/engineering, model dua tahap, diagnostic analysis, dan hyperparameter tuning.

### Batasan masalah

- Sumber data dibatasi pada CCLE (ekspresi gen) dan GDSC (respons obat serta metadata).
- Unit clustering adalah cell line yang berhasil dipasangkan antara GDSC dan CCLE.
- Input clustering berasal dari ekspresi gen. Jaringan asal dan respons obat tidak digunakan untuk membentuk cluster.
- Eksperimen utama memakai 2.000 gen bervariansi tertinggi dan 20 komponen PCA sebagai konfigurasi awal.
- Evaluasi memakai stratified 5-fold CV pada development set; test set terkunci tidak digunakan untuk memilih model.
- Analisis obat dibatasi pada `LN_IC50` yang tersedia dan dilakukan per `DRUG_ID`.
- Hasil tidak dimaksudkan untuk prediksi respons pasien, rekomendasi obat, keputusan klinis, atau klaim sebab-akibat.
