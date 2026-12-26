# Dataset Description

## Sumber data

Proyek menggunakan dua file dataset yang disediakan pada direktori `data/raw/`.

| Dataset | File | Isi | Peran dalam proyek |
|---|---|---|---|
| CCLE | `CCLE_RNAseq_rsem_genes_tpm_20180929.txt.gz` | Ekspresi gen dalam satuan TPM | Sumber fitur utama untuk preprocessing, PCA, dan clustering |
| GDSC | `GDSC_DATASET.csv` | Respons cell line kanker terhadap obat, termasuk `LN_IC50`, serta metadata | Pencocokan cell line, label jaringan untuk evaluasi eksternal, dan analisis respons obat |

## Unit analisis dan pencocokan

Unit analisis clustering adalah cell line yang berhasil dicocokkan antara GDSC dan CCLE. Ringkasan proyek sebelumnya mencatat 621 cell line cocok dari 969 COSMIC_ID unik GDSC. Jumlah sampel aktual dapat bergantung pada tahapan filter dan subset yang digunakan dalam eksperimen.

## Peran variabel

- **Fitur clustering:** ekspresi gen CCLE yang telah diproses.
- **Label jaringan:** digunakan untuk evaluasi eksternal dan interpretasi cluster.
- **Respons obat (`LN_IC50`):** digunakan untuk analisis hilir per `DRUG_ID`.
- Label jaringan dan respons obat tidak digunakan sebagai fitur untuk membentuk cluster.

## Acuan preprocessing awal

1. Filter gen aktif: TPM > 1 pada minimal 10% sampel.
2. Transformasi ekspresi: `log2(TPM + 1)`.
3. Seleksi awal: 2.000 gen dengan varians tertinggi.
4. Standardisasi fitur.
5. Reduksi dimensi menggunakan PCA; baseline awal menggunakan 20 komponen.

Tahap tuning lanjutan dapat menguji jumlah gen dan komponen PCA yang berbeda. Karena itu, konfigurasi aktual setiap eksperimen perlu merujuk notebook dan file konfigurasi milestone terkait.

## Catatan penggunaan

Dataset mentah disimpan di `data/raw/`. Direktori `data/processed/` dan `data/external/` disediakan untuk data turunan atau data tambahan bila diperlukan. Jangan menimpa dataset mentah dengan hasil preprocessing.
