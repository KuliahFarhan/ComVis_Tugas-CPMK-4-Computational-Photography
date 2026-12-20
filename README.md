# CPMK 4 Visi Komputer: Image Inpainting

Tugas individu Muhammad Farhan (NRP 5054241018), EA234503 Visi Komputer.

Tiga digit terakhir NRP adalah 018: D1 genap menentukan Track I (inpainting), D2 mod 3 = 1 menentukan model deep inpainting kedua, dan D3 mod 3 = 0 menentukan mask persegi dengan luas 10%, 25%, dan 40%. Metode yang dibandingkan adalah Telea, LaMa pretrained, dan MAT pretrained.

## Status

Pipeline Telea, LaMa, dan MAT, aplikasi demo Streamlit/CLI, hasil eksperimen pada 14 foto personal, hasil survei lima responden, analisis eksperimen (`CATATAN_ANALISIS.md`), serta draf presentasi PPTX/PDF sudah tersedia. Tahap berikutnya adalah persiapan rekaman video (maks. 8 menit) dan latihan live demo input *unseen*.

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
streamlit run app.py --server.address 127.0.0.1
```

Mask harus berukuran sama dengan gambar dan biner: hitam (0) untuk area diketahui, putih (255) untuk area yang diisi. Demo mengubah ukuran gambar dan mask menjadi 512 × 512; gambar nonpersegi mengalami perubahan rasio aspek. Output berukuran 512 × 512. Pilihan `--device` adalah `auto`, `cpu`, atau `cuda`; Telea selalu memakai CPU. Waktu yang ditampilkan tidak termasuk pemuatan bobot.

Pustaka MAT dalam IOPaint biasanya memuat banyak model lain saat impor; pipeline memuat submodul MAT sebagai namespace agar dependensi model lain tidak ikut diperlukan. Bobot pretrained tidak dilatih ulang pada proyek ini.

Di aplikasi Streamlit, unggah gambar dan buat mask persegi atau unggah mask biner. Pilih metode, atur radius Telea, lalu tekan tombol proses. Hasil dan zoom dapat ditinjau serta diunduh. Untuk metrik, pilih gambar masukan sebagai acuan hanya apabila benar-benar utuh, atau unggah foto acuan terpisah yang cocok; metrik regional saat ini mendukung mask persegi padat. Aplikasi dan CLI menggunakan pipeline yang sama.

## Eksperimen dan metrik

Setelah setup, jalankan `python run_all.py` untuk memproses semua `*_foto.jpg` dalam `data/raw/`. Perintah membuat gambar hasil dan mask, grid serta zoom, tabel metrik per foto dan ringkasan, hasil ablation radius Telea 1/3/5/7/9, dan grafiknya di `results/`. Data, bobot, dan dependensi harus tersedia terlebih dahulu. Saat penggunaan pertama, LPIPS juga mengunduh bobot AlexNet melalui torchvision; lakukan ini sebelum demo offline. Untuk uji teknis saja, tersedia `--data-dir`, `--output`, dan `--limit`; pembatasan foto bukan eksperimen utama.

Foto diperkecil menjadi 512 × 512, lalu setiap foto diproses dengan mask persegi sekitar 10%, 25%, dan 40% dari luas citra. Rasio aktual setelah pembulatan disimpan di tabel. Titik pusat mask per foto ditetapkan dalam `data/mask_positions.csv` dan dipakai bersama untuk seluruh rasio serta ketiga metode. Jalankan `python scripts/preview_masks.py` untuk memeriksa posisinya secara visual sebelum eksperimen. Seed PyTorch 42; implementasi MAT IOPaint menggunakan seed internal 240 untuk latent-nya.

PSNR, SSIM dan LPIPS dihitung untuk seluruh gambar dan crop persegi mask. Metrik seluruh gambar dipengaruhi piksel di luar mask yang tetap sama, jadi hasil regional juga harus dilihat. Setiap metode diberi dua warm-up sintetis sebelum pengukuran. Waktu utama adalah median tiga kali inference dan mencakup transfer tensor terkait, tidak termasuk pemuatan model, metrik, atau penyimpanan. Telea menggunakan CPU sementara model deep dapat menggunakan GPU; perbedaan ini dicatat dan perlu dipertimbangkan saat membandingkan waktu. Hasil waktu bergantung pada perangkat dan beban sistem. Ablation radius menggunakan mask 25% pada semua foto; grafik menunjukkan rata-rata per radius. Waktu ablation dicatat satu kali per radius dan diperlakukan sebagai pengukuran eksploratif.

Hasil survei dari lima responden disimpan tanpa nama di `results/survey/jawaban_anonim.csv`. `run_all.py` menghitung ulang tabel suara jika file tersebut tersedia; perintah ini tidak membuat data responden. Pemilihan tiga kasus gagal dan interpretasi hasil dilakukan mandiri oleh mahasiswa di `CATATAN_ANALISIS.md`. Panduan survei ada di `SURVEI.md`; pemeriksaan silang hasil dapat dijalankan dengan `python scripts/verify_results.py`.

## Data awal

Terdapat 14 foto utama dan 14 frame pendamping, termasuk tambahan tekstur kerikil, karpet, dan kain bermotif. File di `data/raw/` disalin tanpa mengubah isinya; nama file menggunakan nomor pasangan, subjek, dan jenis (`foto` atau `pendamping`). Identitas serta integritas file dapat diperiksa melalui manifest. Metadata EXIF tetap berada di file asli, termasuk informasi lokasi apabila tersedia; akses ke data perlu dikelola sesuai kebutuhan pengumpulan tugas.

Posisi mask tercatat dalam `data/mask_positions.csv` dan pratinjaunya ada di `results/mask_review.jpg`. Kasus kerikil dan kain bermotif digunakan sebagai kandidat tekstur; mask besar pada foto pintu memotong kusen. Seluruh 14 foto personal hanya memuat benda dan lingkungan pribadi tanpa menampilkan wajah/identitas orang lain, sehingga tidak memerlukan izin pihak ketiga.
