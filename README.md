# CPMK 4 Visi Komputer: Image Inpainting

Tugas individu Muhammad Farhan (NRP 5054241018), EA234503 Visi Komputer.

Tiga digit terakhir NRP adalah 018: D1 genap menentukan Track I (inpainting), D2 mod 3 = 1 menentukan model deep inpainting kedua, dan D3 mod 3 = 0 menentukan mask persegi dengan luas 10%, 25%, dan 40%. Metode yang akan dibandingkan adalah Telea, LaMa pretrained, dan satu model deep inpainting lain yang masih akan dipilih.

## Status

Repositori masih dalam tahap persiapan. Data awal dan hipotesis telah dicatat; implementasi, eksperimen, dan petunjuk menjalankan pipeline belum tersedia.

## Struktur awal

- `data/raw/`: tempat foto asli dan frame pendamping NRP.
- `data/manifest.csv`: pasangan foto, metadata EXIF terpilih, nama file asal, dan SHA-256.
- `src/`: kode pipeline dan metode.
- `scripts/`: skrip pendukung.
- `results/`: hasil eksperimen dan visualisasi.

## Data awal

Terdapat 11 foto utama dan 11 frame pendamping. File di `data/raw/` disalin tanpa mengubah isinya; nama file menggunakan nomor pasangan, subjek, dan jenis (`foto` atau `pendamping`). Identitas serta integritas file dapat diperiksa melalui manifest. Metadata EXIF tetap berada di file asli, termasuk informasi lokasi apabila tersedia; akses ke data perlu dikelola sesuai kebutuhan pengumpulan tugas.

Posisi mask, pemilihan final kasus bertekstur, dan kasus mask besar yang memotong struktur masih perlu ditentukan. Foto yang menampilkan orang lain akan digunakan dengan izin; pernyataan izin akan dilengkapi bila relevan.
