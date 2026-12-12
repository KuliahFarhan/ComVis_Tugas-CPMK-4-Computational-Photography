# Logbook

## 12 Desember 2026

- Menelaah instruksi tugas dan menghitung penugasan NRP: Telea, LaMa, model deep kedua, dan mask persegi 10%, 25%, 40%.
- Menyiapkan struktur awal repositori dan mencatat hipotesis sebelum eksperimen utama. MAT Places 512 menjadi kandidat model kedua yang masih perlu diuji pada perangkat.
- Mengumpulkan 11 foto utama dan 11 frame pendamping dari mahasiswa. Foto dompet diganti mahasiswa untuk menyembunyikan informasi identitas pada kartu.
- Memeriksa pasangan secara visual dan membaca metadata kamera serta tanggal pada seluruh berkas. Semua file memiliki metadata GPS; tidak ada koordinat yang disalin ke manifest. Keberadaan EXIF tidak membuktikan seluruh metadata asli utuh.
- Menyalin file tanpa mengubah isi ke `data/raw/`; SHA-256 setiap salinan cocok dengan sumber. Membuat `data/manifest.csv` untuk mencatat pasangan, metadata terpilih, dan hash.
- Pemeriksaan awal: beberapa foto memiliki struktur yang dapat dijadikan kandidat mask besar; posisi mask belum dibuat. Kandidat tekstur pada kain dan meja perlu ditinjau saat menentukan mask; tambahan foto dengan tekstur lebih jelas dapat memperkuat dataset. Sebagian tahun pada kertas pendamping foto charger tertutup jari.
- Keputusan berikutnya: tentukan kasus dan lokasi mask, periksa apakah dua kasus tekstur memadai, dan uji kompatibilitas model. Belum ada eksperimen atau hasil metrik.
- Menyiapkan environment WSL Python 3.11 dan mengunduh bobot LaMa serta MAT dengan verifikasi checksum. Menguji Telea, LaMa, dan MAT pada gambar sintetis 512 × 512 untuk memeriksa operasi dan pelestarian piksel di luar mask; ini bukan eksperimen pada data personal. LaMa dan MAT dapat berjalan pada GPU RTX 3050 6 GB pada uji ini.
- Menyiapkan evaluasi PSNR, SSIM, dan LPIPS beserta `run_all.py`, grid, zoom, dan grafik ablation. Pada uji metrik sintetis, gambar identik menghasilkan SSIM 1 dan LPIPS 0. Uji alur dengan satu gambar sintetis menghasilkan 9 prediksi dan 5 variasi radius; tidak disimpan sebagai hasil eksperimen personal. Bobot AlexNet untuk LPIPS diunduh pada penggunaan pertama.
- Berikutnya: tentukan dan periksa posisi mask pada data personal, termasuk dua kasus bertekstur dan satu kasus struktur; setelah itu jalankan eksperimen utama dan analisis mandiri.
- Audit posisi awal menemukan pusat mask bergeser antar rasio dan sebagian mask tekstur tidak berada pada area yang dimaksud. Posisi diperbaiki menjadi pusat tetap per foto dalam `data/mask_positions.csv`, dan skrip pratinjau ditambahkan. Kasus kain pada dua foto awal berasal dari alas yang sama; mahasiswa bersedia menambahkan dua pasangan tekstur yang lebih jelas. Satu warm-up sintetis per metode ditambahkan sebelum pengukuran waktu.
- Menyiapkan aplikasi Streamlit lokal yang memanggil pipeline yang sama dengan CLI. Uji browser menggunakan gambar sintetis memeriksa unggah gambar, mask persegi, proses ketiga metode, dan tersedianya tiga tombol unduh. Pengujian ini bukan eksperimen data personal.
- Mahasiswa menambahkan tiga pasangan foto kerikil/batako, karpet, dan kain bermotif. Keenam file disalin tanpa mengubah isinya, SHA-256 dicocokkan, dan manifest diperbarui. Pratinjau menunjukkan mask pada kerikil dan kain bermotif serta mask 40% memotong kusen pintu.
- Pilot pada foto 05, 07, dan 08 berhasil untuk tiga rasio dan tiga metode. Satu proses LaMa awal terukur jauh lebih lama meski sudah warm-up, sehingga konfigurasi utama diubah menjadi dua warm-up dan median tiga inference; ketiga nilai mentah juga dicatat. Pilot sebelumnya tidak dianggap sebagai hasil eksperimen utama.
- Setup dependensi di environment Python 3.11 terpisah berhasil untuk impor PyTorch CUDA, OpenCV, Streamlit dan LPIPS. Uji pertama menggunakan `/tmp` dihentikan karena kapasitas sementara hampir penuh; environment uji dipindahkan ke penyimpanan WSL.
- Eksperimen utama pada 14 foto, tiga rasio, dan tiga metode selesai menghasilkan 126 kombinasi. Pemeriksaan silang mengecek kelengkapan, mask, piksel di luar mask, PSNR, SSIM, dan median waktu. LPIPS dihitung ulang pada tiga hasil foto kerikil dengan mask 25% dan cocok. Penilaian subjektif dan analisis kasus gagal masih menunggu responden dan mahasiswa.
- Setup ulang pada environment Python 3.11 terpisah diuji dengan satu foto dan sembilan kombinasi metode-mask: kesembilan file prediksi identik dan metrik cocok dalam toleransi 1e-5. Ini bukan uji ulang seluruh 14 foto.
- Uji reproduksi lengkap di environment Python 3.11 terpisah pada semua 14 foto menghasilkan 126 prediksi dan 42 mask yang identik byte demi byte. Enam metrik pada 126 baris utama dan 70 baris ablation cocok; waktu tidak dibandingkan karena bergantung kondisi runtime.
- Ablation Telea diperluas ke 14 foto untuk lima nilai radius pada mask 25% (70 kombinasi). Nilai metrik radius 3 pada 14 foto cocok dengan hasil Telea utama pada rasio yang sama. Grafik memperlihatkan rata-rata; interpretasi harus ditulis mahasiswa.
- Aplikasi diperluas agar foto acuan dapat diunggah terpisah untuk metrik; tanpa acuan, pemrosesan tetap dapat dijalankan. Aplikasi memperingatkan jika acuan dan input berbeda di luar mask.

Catat perkembangan berikutnya secara berkala, termasuk progres minggu 16 sesuai rubrik.
