# CPMK 4 Visi Komputer: Image Inpainting

Tugas individu Muhammad Farhan (NRP 5054241018), EA234503 Visi Komputer.

Tiga digit terakhir NRP adalah 018: D1 genap menentukan Track I (inpainting), D2 mod 3 = 1 menentukan model deep inpainting kedua, dan D3 mod 3 = 0 menentukan mask persegi dengan luas 10%, 25%, dan 40%. Metode yang akan dibandingkan adalah Telea, LaMa pretrained, dan satu model deep inpainting lain yang masih akan dipilih.

## Status

Data awal dan hipotesis telah dicatat. Pipeline Telea, LaMa, dan MAT tersedia; eksperimen pada dataset personal belum dijalankan.

## Struktur awal

- `data/raw/`: tempat foto asli dan frame pendamping NRP.
- `data/manifest.csv`: pasangan foto, metadata EXIF terpilih, nama file asal, dan SHA-256.
- `src/`: kode pipeline dan metode.
- `scripts/`: skrip pendukung.
- `results/`: hasil eksperimen dan visualisasi.

## Setup dan demo

Environment yang diuji: WSL Linux, Python 3.11, PyTorch 2.5.1, torchvision 0.20.1, CUDA 12.4, dan GPU RTX 3050 6 GB. Contoh setup di WSL (butuh Python 3.11 dan akses internet saat setup):

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu124
pip install -r requirements.txt
pip install --no-deps 'git+https://github.com/Sanster/IOPaint.git@61a759fb3f332bacdce8b2813f4837495c9b86e0'
python scripts/download_weights.py
```

Skrip mengunduh bobot LaMa dan MAT dari rilis IOPaint, memeriksa checksum, dan menyimpannya di `weights/` yang tidak di-commit. Implementasi MAT memakai IOPaint pada revisi di atas; LaMa menggunakan bobot TorchScript dari rilis IOPaint.

```bash
python demo.py --image gambar.jpg --mask mask.png --method telea --radius 3 --output hasil.png
python demo.py --image gambar.jpg --mask mask.png --method lama --device auto --output hasil_lama.png
python demo.py --image gambar.jpg --mask mask.png --method mat --device auto --output hasil_mat.png
```

Mask harus berukuran sama dengan gambar dan biner: hitam (0) untuk area diketahui, putih (255) untuk area yang diisi. Demo mengubah ukuran gambar dan mask menjadi 512 × 512; gambar nonpersegi mengalami perubahan rasio aspek. Output berukuran 512 × 512. Pilihan `--device` adalah `auto`, `cpu`, atau `cuda`; Telea selalu memakai CPU. Waktu yang ditampilkan tidak termasuk pemuatan bobot.

Pustaka MAT dalam IOPaint biasanya memuat banyak model lain saat impor; pipeline memuat submodul MAT sebagai namespace agar dependensi model lain tidak ikut diperlukan. Bobot pretrained tidak dilatih ulang pada proyek ini.

## Data awal

Terdapat 11 foto utama dan 11 frame pendamping. File di `data/raw/` disalin tanpa mengubah isinya; nama file menggunakan nomor pasangan, subjek, dan jenis (`foto` atau `pendamping`). Identitas serta integritas file dapat diperiksa melalui manifest. Metadata EXIF tetap berada di file asli, termasuk informasi lokasi apabila tersedia; akses ke data perlu dikelola sesuai kebutuhan pengumpulan tugas.

Posisi mask, pemilihan final kasus bertekstur, dan kasus mask besar yang memotong struktur masih perlu ditentukan. Foto yang menampilkan orang lain akan digunakan dengan izin; pernyataan izin akan dilengkapi bila relevan.
