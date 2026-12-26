# Data Directory

Direktori ini menyimpan dataset mentah dan menyediakan lokasi untuk data hasil pemrosesan.

## Struktur

```text
data/
├── raw/
│   ├── GDSC_DATASET.csv
│   └── CCLE_RNAseq_rsem_genes_tpm_20180929.txt.gz
├── processed/
└── external/
```

## Dataset mentah

| File | Deskripsi | Penggunaan |
|---|---|---|
| `GDSC_DATASET.csv` | Data respons obat cell line kanker dan metadata terkait | Pencocokan sampel, label jaringan, dan analisis `LN_IC50` |
| `CCLE_RNAseq_rsem_genes_tpm_20180929.txt.gz` | Data ekspresi gen CCLE dalam TPM | Fitur utama untuk preprocessing dan clustering |

## Aturan penggunaan

- Simpan file sumber/mentah di `data/raw/`.
- Simpan data hasil preprocessing di `data/processed/` bila notebook menghasilkan file turunan.
- Gunakan `data/external/` untuk data tambahan di luar dua dataset utama.
- Jangan menimpa atau mengubah file mentah secara langsung.
- Periksa ketentuan akses dan redistribusi dari sumber dataset sebelum membagikan data mentah.
- Jika nama atau lokasi file berubah, sesuaikan path pada notebook dan dokumentasi terkait.
