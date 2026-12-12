# Deklarasi Penggunaan AI

Catatan ini akan diperbarui selama pengerjaan tugas. Setiap penggunaan dicatat sesuai bantuan yang benar-benar diterima.

| Alat | Tujuan | Prompt utama | Bagian dari AI | Yang diubah dan alasan |
|---|---|---|---|---|
| Codex (GPT-6) | Memahami instruksi, menyiapkan struktur awal repo, dan merapikan hipotesis yang diberikan mahasiswa. | Memahami tugas dalam repo; menyiapkan tahap 1; memilih kandidat model; merapikan hipotesis ke Markdown. | `README.md`, `.gitignore`, struktur awal repo, serta perapian dan penjelasan pengujian di `HIPOTESIS.md`. | Hipotesis H1–H5 dan prediksi diberikan oleh mahasiswa. AI merapikan format, memperjelas bahwa hasil masih prediksi, serta menambahkan penjelasan evaluasi dan pencatatan perangkat. |
| Codex (GPT-6) | Memeriksa dan mengatur data awal, serta mencatat proses. | Memeriksa foto personal; merapikan nama file, membuat manifest dan menyimpan foto di repo. | `data/manifest.csv`, penamaan salinan di `data/raw/`, pembaruan `README.md`, dan `LOGBOOK.md`. | Foto berasal dari mahasiswa; file disalin tanpa mengubah isi. Metadata dan hash dibaca dari file untuk membantu pemeriksaan. |
| Codex (GPT-6) | Menyiapkan pipeline inpainting dan demo. | Kerjakan tahap 5 dan 6, termasuk commit terpisah. | `src/masks.py`, `src/pipeline.py`, `demo.py`, `scripts/download_weights.py`, dependensi dan dokumentasi. | AI mengintegrasikan metode pretrained, membuat validasi dan uji teknis sintetis; mahasiswa perlu mempelajari dan mampu menjelaskan kode. |
| Codex (GPT-6) | Menyiapkan evaluasi dan reproduksi. | Kerjakan tahap 5 dan 6, termasuk commit terpisah. | `src/metrics.py`, `run_all.py`, dan dokumentasi evaluasi. | AI mengimplementasikan metrik dan pembuatan tabel serta gambar. Tidak ada analisis hasil atau data responden yang dibuat oleh AI. |
| Codex (GPT-6) | Audit pipeline, pemilihan titik mask, dan aplikasi lokal. | Selesaikan tahapan sampai sebelum pembuatan PPT dan commit setiap progres. | `data/mask_positions.csv`, `scripts/preview_masks.py`, perubahan pada mask dan waktu, serta `app.py`. | AI meninjau posisi mask dan membangun antarmuka yang memanggil pipeline; mahasiswa tetap perlu meninjau kasus dan memahami kode. |
| Codex (GPT-6) | Menjalankan eksperimen, pemeriksaan silang, dan menyiapkan survei kosong. | Lanjutkan delapan tahap hingga sebelum PPT. | Hasil `results/`, `scripts/verify_results.py`, skrip dan instruksi survei, serta lembar kerja analisis. | AI tidak membuat jawaban responden atau menuliskan analisis kegagalan dan perbandingan hipotesis dengan hasil. |
| Codex (GPT-6) | Menyediakan bahan belajar teori dan persiapan demo. | Menyelesaikan tahapan sebelum pembuatan PPT. | `METODE.md` dan `PERSIAPAN_DEMO.md`. | Teori diringkas dari sumber yang dicantumkan; mahasiswa perlu mempelajari sumber dan menjelaskan kode serta hasil sendiri. |

## Contoh saran AI yang salah atau kurang tepat

Dalam percakapan awal, AI menyatakan bahwa foto di kafe termasuk lingkungan pribadi. Setelah instruksi tugas diperiksa kembali, rumusan itu terlalu pasti: instruksi menyebut kampus ITS dan/atau lingkungan pribadi, tanpa menyebut kafe secara eksplisit. AI kemudian mengoreksi jawabannya dengan menyarankan konfirmasi ke dosen atau menggunakan foto rumah/kampus sebagai tambahan. Kelayakan lokasi kafe tetap perlu dipastikan bila ada keraguan.

Implementasi awal AI juga memakai seed yang sama untuk tiap ukuran mask tetapi memilih koordinat acak dalam rentang yang berubah menurut ukuran persegi. Pemeriksaan pratinjau menunjukkan pusat mask bergeser antar rasio. Kode diperbaiki dengan menentukan pusat per foto di `data/mask_positions.csv`; pengujian kemudian memeriksa bahwa pusat untuk tiga rasio tetap selaras dan luas mendekati target.
