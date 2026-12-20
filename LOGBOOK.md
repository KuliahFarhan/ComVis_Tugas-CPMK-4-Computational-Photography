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
- Pemeriksaan tambahan menemukan 85 gambar grid/grafik dan 6 gambar ablation juga identik dengan hasil reproduksi. Aplikasi diuji dengan acuan terpisah serta menolak acuan berukuran berbeda dan mask nonbiner. Paket survei tanpa kunci disiapkan; responden akan dikumpulkan mahasiswa kemudian.
- Audit sebelum survei menemukan susunan acak awal tidak seimbang antarposisi. Sebelum dibagikan, urutan diperbaiki menggunakan enam permutasi yang diacak, sehingga setiap metode muncul dua kali pada setiap posisi A/B/C. README juga diperbarui agar statusnya sesuai dengan eksperimen yang telah berjalan.
- Atas permintaan mahasiswa, kasus survei 1, 3, dan 5 diganti dengan hasil eksperimen lain agar contoh memiliki variasi tampilan. Kasus 2, 4, dan 6 serta pemetaan urutan metode untuk setiap nomor tetap sama. Kasus dipilih secara sengaja, sehingga suara hanya menggambarkan enam kasus survei tersebut.
- Mahasiswa meminta penggantian kembali kasus 1, 3, dan 5 dengan contoh yang memiliki setidaknya satu hasil yang secara visual tampak mendekati gambar asal. Kandidat ditinjau berdampingan dengan ground truth; dipilih foto charger/notebook, notebook/pulpen, dan tas. Penilaian realisme tetap dilakukan responden dan pilihan kasus ini tidak mewakili pemilihan acak.
- Atas permintaan berikutnya, kasus 1 dan 3 diganti lagi menjadi foto kursi dan kain bermotif dengan mask 10%; empat kasus lainnya tetap. Jumlah kasus untuk setiap rasio mask dalam survei tidak lagi sama, dan keterbatasan ini dicatat di `SURVEI.md`.
- Mahasiswa meminta agar kasus 3 dikembalikan ke gambar sebelumnya, yaitu notebook/pulpen dengan mask 40%. Lima kasus lainnya tetap. Dengan perubahan ini, masing-masing rasio mask muncul dua kali dalam survei.
- Atas permintaan mahasiswa, tiga kasus ditambahkan: gelas dengan mask 10%, kain bermotif dengan mask 25%, dan karpet dengan mask 40%. Survei menjadi sembilan kasus dengan tiga kasus per rasio; enam kasus sebelumnya dipertahankan. Setiap metode tampil tiga kali pada tiap posisi A/B/C secara keseluruhan.
- Mahasiswa meminta kasus 7 dan 9 diganti. Kasus 7 menggunakan foto dompet dengan mask 10%, dan kasus 9 menggunakan foto kerikil dengan mask 40%. Foto kerikil juga dipakai pada kasus 2 dengan mask 25%; keduanya bukan foto yang berbeda. Tujuh kasus lain serta pemetaan posisi metode tetap.
- Label Input/A/B/C pada sembilan gambar survei diperbesar atas permintaan mahasiswa agar lebih terbaca di formulir. Konten gambar dan pemetaan metode tetap sama.
- Atas usulan mahasiswa, panduan deskripsi survei diperjelas dengan menyebut variasi luas mask 10%, 25%, dan 40% serta tiga metode pengisian. Perubahan pada Google Form dilakukan oleh mahasiswa; gambar dan kunci metode tidak diubah.
- Ablation Telea diperluas ke 14 foto untuk lima nilai radius pada mask 25% (70 kombinasi). Nilai metrik radius 3 pada 14 foto cocok dengan hasil Telea utama pada rasio yang sama. Grafik memperlihatkan rata-rata; interpretasi harus ditulis mahasiswa.
- Aplikasi diperluas agar foto acuan dapat diunggah terpisah untuk metrik; tanpa acuan, pemrosesan tetap dapat dijalankan. Aplikasi memperingatkan jika acuan dan input berbeda di luar mask.

## 13 Desember 2026

- Menyebarkan Google Form penilaian subjektif berisi 9 kasus (masing-masing 3 kasus untuk mask 10%, 25%, dan 40% dengan posisi metode A/B/C teracak seimbang) kepada responden tanpa menyertakan nama metode maupun kunci jawaban.
- Keputusan berikutnya: menunggu kelengkapan minimal 5 respons nyata sebelum merekap suara terhadap kunci.

## 16 Desember 2026

- Mahasiswa memberikan file Excel jawaban Google Form. Terdapat lima respons dengan sembilan pilihan A/B/C lengkap; mahasiswa mengonfirmasi bahwa semua respons berasal dari responden sungguhan dan memakai isi gambar serta urutan A/B/C final.
- Membuat salinan jawaban anonim berdasarkan urutan baris tanpa menyalin nama atau cap waktu. Menghitung suara total, per kasus, dan per rasio menggunakan kunci; hasil total dicek ulang langsung terhadap isi Excel. Hasil dan skrip tersimpan di `results/survey/` dan `scripts/summarize_survey.py`.
- Berikutnya: mahasiswa meninjau hasil dan menulis perbandingan hipotesis dengan hasil serta minimal tiga kasus gagal secara mandiri sesuai ketentuan dosen.
- Menyusun draf presentasi 14 slide menggunakan template yang diberikan mahasiswa, tabel dan gambar eksperimen, hasil survei, dan tangkapan layar aplikasi Streamlit. Interpretasi ablation, perbandingan hipotesis, tiga kasus gagal, dan kesimpulan akhir disediakan sebagai bagian yang harus dilengkapi mahasiswa.
- Mengganti desain draf dengan template PPT IF yang diberikan mahasiswa dan menambahkan satu slide pengantar Telea, LaMa, dan MAT; jumlah slide menjadi 15. Bagian analisis tetap untuk diisi sendiri.

## 17 Desember 2026

- Melakukan setup dan pengecekan aplikasi Streamlit (`app.py`) secara lokal sebagai persiapan demo interaktif untuk ketiga metode (Telea, LaMa, dan MAT).
- Keputusan berikutnya: meninjau ulang seluruh metrik, grafik ablation, survei, dan gambar hasil zoom untuk menyusun analisis akhir.

## 20 Desember 2026

- Melakukan analisis ulang seluruh hasil eksperimen (126 kombinasi utama pada 14 foto, 70 kombinasi ablation radius Telea pada mask 25%, serta 45 suara survei dari 5 responden).
- Melengkapi `CATATAN_ANALISIS.md` dengan interpretasi trade-off kualitas dan waktu komputasi $O(r^2)$ pada ablation radius Telea, evaluasi teknis hipotesis H1–H5 (termasuk *perception–distortion tradeoff* pada MAT dan perbedaan perilaku waktu CPU vs GPU), serta tiga kasus gagal yang seimbang mewakili ketiga metode: Telea (`12_kerikil_batako_foto.jpg` mask 25%), MAT (`14_kain_bermotif_foto.jpg` mask 25%), dan LaMa (`01_ac_foto.jpg` mask 40%).
- Memperbarui Slide 10–14 pada `presentasi/PPT_CPMK4_Image_Inpainting_Farhan_DRAFT.pptx`, mengekspor ulang PDF agar sinkron, dan mengeluarkan `presentasi/build_presentation.py` dari tracking Git (ditambahkan ke `.gitignore`).
- Keputusan berikutnya: uji coba demo pada foto dan mask *unseen* baru, menyiapkan penjelasan baris per baris satu fungsi inti untuk rekaman video (maks. 8 menit), serta finalisasi pengumpulan sebelum 23 Desember 2026.
