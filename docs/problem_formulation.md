# Problem Formulation

## Project ID B15

**Topik:** Karakteristik Ekspresi Gen Berdasarkan Sampel (Reduksi Dimensi dan Pencarian Pola).

## Latar belakang masalah

Data ekspresi gen cell line kanker memiliki dimensi tinggi. Banyaknya gen yang diukur membuat pola kemiripan antar-sampel sulit diamati secara langsung. Proyek ini menggunakan reduksi dimensi dan clustering untuk mengeksplorasi kelompok cell line berdasarkan kemiripan profil ekspresi gennya.

## Rumusan masalah

Bagaimana mereduksi data ekspresi gen berdimensi tinggi dan menemukan pola pengelompokan cell line kanker berdasarkan kemiripan ekspresi gen? Bagaimana karakteristik cluster yang terbentuk jika ditinjau dari jaringan asal dan respons obat yang tersedia?

## Tujuan

1. Melakukan preprocessing dan reduksi dimensi pada data ekspresi gen.
2. Membentuk cluster cell line berdasarkan fitur ekspresi gen.
3. Membandingkan hasil beberapa metode clustering menggunakan metrik evaluasi yang sesuai.
4. Menginterpretasikan cluster berdasarkan metadata jaringan dan menganalisis hubungan cluster dengan respons obat secara hilir.

## Pendekatan

Proyek menggunakan unsupervised learning. PCA digunakan untuk reduksi dimensi, sedangkan metode clustering yang dieksplorasi mencakup K-Means, Agglomerative/Ward, DBSCAN, Gaussian Mixture Model, dan Single Linkage pada eksperimen kandidat. Eksperimen lanjutan mencakup rekayasa/seleksi fitur, diagnostik cluster, dan tuning hyperparameter.

## Batasan masalah

- Data utama berasal dari CCLE untuk ekspresi gen dan GDSC untuk metadata serta respons obat.
- Unit analisis adalah cell line yang berhasil dipasangkan antara kedua sumber data.
- Fitur pembentukan cluster berasal dari ekspresi gen CCLE.
- Label jaringan digunakan untuk evaluasi eksternal dan interpretasi, bukan sebagai input clustering.
- `LN_IC50` digunakan untuk analisis hilir, bukan sebagai input clustering.
- Evaluasi dan pemilihan model dilakukan menggunakan development set; locked test set tidak digunakan untuk tuning.
- Hasil merupakan analisis pada data cell line dan tidak dimaksudkan sebagai prediksi respons pasien, rekomendasi obat, atau keputusan klinis.
