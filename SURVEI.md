# Panduan penilaian subjektif

Setelah eksperimen utama selesai, jalankan `python scripts/prepare_survey.py`. Skrip membuat enam gambar kasus di `results/survey/`. Setiap kasus menampilkan input dan tiga hasil berlabel A, B, C. Enam kemungkinan urutan metode diacak secara deterministik dan digunakan masing-masing satu kali, sehingga setiap metode muncul dua kali pada tiap posisi.

Keenam kasus dipilih secara sengaja untuk mencakup variasi gambar, ukuran mask, dan hasil visual; kasus tidak dipilih secara acak dari seluruh dataset. Karena itu, jumlah suara menjelaskan preferensi responden pada enam kasus ini, bukan estimasi yang mewakili seluruh foto. Survei mencakup tiga kasus mask 10%, dua kasus mask 25%, dan satu kasus mask 40%.

## Instruksi untuk responden

Untuk setiap kasus, lihat area hitam pada gambar input, kemudian pilih satu hasil (A, B, atau C) yang menurut Anda paling realistis dan menyatu dengan bagian di sekitarnya. Jawab berdasarkan tampilan gambar; Anda tidak perlu mengetahui nama metodenya.

## Membuat Google Form secara manual

Judul yang bisa digunakan: **Penilaian Hasil Image Inpainting — Visi Komputer**. Pada deskripsi, salin instruksi untuk responden di atas. Ekstrak `untuk_responden.zip`, kemudian untuk setiap baris berikut tambahkan gambarnya dan sebuah pertanyaan pilihan ganda wajib dengan pilihan **A**, **B**, dan **C**.

| Pertanyaan | Gambar | Teks pertanyaan |
|---|---|---|
| Kasus 1 | `kasus_01.png` | Hasil mana yang paling realistis pada kasus 1? |
| Kasus 2 | `kasus_02.png` | Hasil mana yang paling realistis pada kasus 2? |
| Kasus 3 | `kasus_03.png` | Hasil mana yang paling realistis pada kasus 3? |
| Kasus 4 | `kasus_04.png` | Hasil mana yang paling realistis pada kasus 4? |
| Kasus 5 | `kasus_05.png` | Hasil mana yang paling realistis pada kasus 5? |
| Kasus 6 | `kasus_06.png` | Hasil mana yang paling realistis pada kasus 6? |

Jangan aktifkan pengacakan urutan pertanyaan atau pilihan, karena gambar, nomor kasus, dan label A/B/C harus tetap berpasangan. Tidak perlu meminta nama atau alamat email; periksa pengaturan formulir agar pengumpulan email tidak aktif. Periksa pratinjau formulir untuk memastikan setiap gambar terlihat cukup jelas sebelum dibagikan.

## Pencatatan jawaban

Minta minimal lima orang yang benar-benar menilai. Gunakan ID anonim seperti R01, R02, dan seterusnya. Setiap responden memberikan satu pilihan A/B/C untuk masing-masing dari enam kasus. Catat jawaban sebenarnya di salinan `template_jawaban.csv`; jangan mengisi jawaban perkiraan.

Jika tidak meminta ID dalam formulir, berikan ID anonim berdasarkan urutan baris jawaban saat memindahkan hasilnya ke template. Pertahankan satu baris per respons dan jangan memasukkan data uji coba sendiri sebagai jawaban responden.

Bagikan `untuk_responden.zip`, yang hanya berisi enam gambar dan petunjuk, atau bagikan gambar beserta instruksi secara terpisah. **Jangan bagikan `kunci_jangan_bagikan.csv` sebelum penilaian selesai** karena berisi pemetaan label ke metode. Setelah semua jawaban terkumpul, gunakan kunci untuk menghitung jumlah suara per metode; jelaskan juga jumlah responden dan kasus. Karena setiap responden memberi enam suara, total suara adalah enam kali jumlah responden lengkap.

Data foto bersifat personal. Pastikan penerima survei memiliki akses yang sesuai dan hanya bagikan gambar yang diperlukan. Tidak perlu mengumpulkan nama atau data pribadi responden.

Setelah jawaban diisi dalam CSV, jalankan `python scripts/summarize_survey.py path/ke/jawaban.csv`. Skrip memeriksa minimal lima responden dengan ID unik dan jawaban lengkap, lalu membuat `results/survey/suara.csv`. Jangan menjalankan ini dengan data contoh sebagai hasil tugas.
