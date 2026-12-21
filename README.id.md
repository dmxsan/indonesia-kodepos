# Kode Pos Indonesia

[English](README.md) · [Bahasa Indonesia](README.id.md)

Data kode pos desa dan kelurahan dengan `KDEPUM` sebagai pengenal wilayah. Kode ini sama dengan yang digunakan dalam [rilis Indonesia Administrative Boundaries `v2026.06`](https://github.com/dmxsan/indonesia-admin-boundaries/releases/tag/v2026.06). Gunakan `KDEPUM` untuk menggabungkan kode pos dengan data batas desa atau kelurahan. Simpan kedua kode sebagai teks.

- **Rilis Terpasang:** Unduh file berversi dan `SHA256SUMS.txt` dari [Rilis `v2026.12`](https://github.com/dmxsan/indonesia-kodepos/releases/tag/v2026.12).
- **Pencarian Interaktif:** Cari desa dan kode pos langsung di peta pada [XLab Boundary Explorer](https://lab.dmxsan.dev/indo-boundaries/).

| File | Isi |
| --- | --- |
| [CSV](data/kodepos.csv) | 83.529 kode wilayah dengan nama wilayah, kode pos, dan sumber |
| [JSON](data/kodepos.json) | Kode pos dan sumber berdasarkan `KDEPUM` |
| [Audit](audit/KODEPOS-AUDIT.md) | Metode pencocokan, rekap provinsi, dan daftar kasus yang belum selesai |

Direktori Pos Indonesia mendukung 83.512 hasil pencocokan. Dari 17 sisanya, 14 memakai nilai dari tabel komunitas yang belum terverifikasi dan tiga desa relokasi masih memiliki kode pos kosong. Periksa `postcode_source` sebelum menggunakan data. Tanggal pengecekan menunjukkan waktu akses ke direktori. Tanggal mulai berlaku untuk masing-masing kode pos belum diketahui. Untuk pengiriman, konfirmasikan alamat lengkap ke [Pos Indonesia](https://kodepos.posindonesia.co.id/).

## Contoh Penggabungan

Gabungkan `indonesia-kodepos-v2026.12.csv` dengan GeoJSON `05-villages` dari `indonesia-admin-boundaries` menggunakan `KDEPUM` sebagai teks:

```python
import geopandas as gpd
import pandas as pd

villages = gpd.read_file("Kota_Surakarta.geojson")
postcodes = pd.read_csv(
    "https://github.com/dmxsan/indonesia-kodepos/releases/download/v2026.12/indonesia-kodepos-v2026.12.csv",
    dtype={"KDEPUM": str, "postcode": str},
)
joined = villages.merge(postcodes[["KDEPUM", "postcode", "postcode_source"]], on="KDEPUM", how="left")
```

Lihat [petunjuk membangun ulang dataset](README.md#rebuild) untuk sumber data, checksum, dan perintah yang digunakan.
