# Dataset Description

## Project B15

Proyek menggunakan dua dataset yang saling melengkapi:

| Dataset | Isi | Unit observasi | Ukuran yang dilaporkan |
|---|---|---|---|
| GDSC (`GDSC_DATASET.csv`) | Respons cell line kanker terhadap obat, termasuk `LN_IC50`, serta metadata | Satu pasangan cell line–obat | 242.035 baris, 19 kolom; 969 COSMIC_ID unik |
| CCLE (`CCLE_RNAseq_rsem_genes_tpm_20180929.txt.gz`) | Ekspresi gen dalam TPM | Satu cell line | 1.019 cell line, 57.820 gen |

Sumber dan ringkasan ini mengikuti *Laporan UTS Milestone (Kelompok 7)*, bagian B. GDSC digunakan untuk respons obat dan metadata; CCLE merupakan sumber utama fitur ekspresi gen.

## Pencocokan

Unit analisis clustering adalah cell line yang berhasil dicocokkan antara GDSC dan CCLE. Laporan mencatat 621 cell line cocok dari 969 cell line unik GDSC (64,1%). Karena itu, analisis gabungan dapat mengalami bias seleksi dan tidak otomatis mewakili semua cell line.

## Peran variabel

- **Input clustering:** ekspresi gen CCLE yang telah diproses dan direduksi dengan PCA.
- **Evaluasi eksternal/interpretasi:** label jaringan asal seperti `tissue_major`/`tissue_ccle`.
- **Analisis hilir:** `LN_IC50` GDSC, dianalisis per `DRUG_ID`.
- Metadata jaringan dan respons obat tidak digunakan sebagai input pembentukan cluster.

## Preprocessing ekspresi yang direncanakan

1. Gen aktif: TPM > 1 pada minimal 10% sampel.
2. Transformasi `log2(TPM + 1)`.
3. Memilih 2.000 gen dengan varians tertinggi.
4. Standardisasi z-score.
5. PCA, dengan 20 PC sebagai representasi utama pada eksperimen awal.

Laporan mencatat 19.809 gen lolos filter aktif. Angka aktual dapat berbeda antar eksperimen apabila filter dihitung hanya pada subset training fold, sebagaimana pipeline validasi yang mencegah kebocoran data.

## Batasan

Analisis terbatas pada dua sumber tersebut dan cell line yang berhasil dicocokkan. Hasil tidak otomatis berlaku pada populasi pasien atau dataset lain. Perbedaan statistik `LN_IC50` bukan bukti kausalitas atau efektivitas klinis.
