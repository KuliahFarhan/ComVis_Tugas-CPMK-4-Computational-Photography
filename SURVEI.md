# Panduan penilaian subjektif

Setelah eksperimen utama selesai, jalankan `python scripts/prepare_survey.py`. Skrip membuat sembilan gambar kasus di `results/survey/`. Setiap kasus menampilkan input dan tiga hasil berlabel A, B, C. Urutan metode ditetapkan secara acak dan seimbang sehingga setiap metode muncul tiga kali pada tiap posisi secara keseluruhan.

Kesembilan kasus dipilih secara sengaja untuk mencakup variasi gambar, ukuran mask, dan hasil visual; kasus tidak dipilih secara acak dari seluruh dataset. Karena itu, jumlah suara menjelaskan preferensi responden pada sembilan kasus ini, bukan estimasi yang mewakili seluruh foto. Setiap ukuran mask (10%, 25%, 40%) muncul pada tiga kasus. Keseimbangan posisi dihitung untuk keseluruhan kasus, bukan dijamin pada setiap ukuran mask.

Kasus 2 dan 9 menggunakan foto kerikil yang sama dengan luas mask berbeda. Karena itu, sembilan kasus survei terdiri dari delapan foto berbeda; setiap kasus tetap dinilai sebagai pertanyaan terpisah.

## Instruksi untuk responden

Dalam tugas ini, sebagian area pada setiap foto sengaja dihilangkan dengan ukuran 10%, 25%, atau 40% dari luas gambar. Bagian yang hilang kemudian diisi kembali menggunakan tiga metode berbeda.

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
| Kasus 7 | `kasus_07.png` | Hasil mana yang paling realistis pada kasus 7? |
| Kasus 8 | `kasus_08.png` | Hasil mana yang paling realistis pada kasus 8? |
| Kasus 9 | `kasus_09.png` | Hasil mana yang paling realistis pada kasus 9? |

Jangan aktifkan pengacakan urutan pertanyaan atau pilihan, karena gambar, nomor kasus, dan label A/B/C harus tetap berpasangan. Tidak perlu meminta nama atau alamat email; periksa pengaturan formulir agar pengumpulan email tidak aktif. Periksa pratinjau formulir untuk memastikan setiap gambar terlihat cukup jelas sebelum dibagikan.

## Pencatatan jawaban

Minta minimal lima orang yang benar-benar menilai. Gunakan ID anonim seperti R01, R02, dan seterusnya. Setiap responden memberikan satu pilihan A/B/C untuk masing-masing dari sembilan kasus. Catat jawaban sebenarnya di salinan `template_jawaban.csv`; jangan mengisi jawaban perkiraan.

Jika tidak meminta ID dalam formulir, berikan ID anonim berdasarkan urutan baris jawaban saat memindahkan hasilnya ke template. Pertahankan satu baris per respons dan jangan memasukkan data uji coba sendiri sebagai jawaban responden.

Bagikan `untuk_responden.zip`, yang hanya berisi sembilan gambar dan petunjuk, atau bagikan gambar beserta instruksi secara terpisah. **Jangan bagikan `kunci_jangan_bagikan.csv` sebelum penilaian selesai** karena berisi pemetaan label ke metode. Setelah semua jawaban terkumpul, gunakan kunci untuk menghitung jumlah suara per metode; jelaskan juga jumlah responden dan kasus. Karena setiap responden memberi sembilan suara, total suara adalah sembilan kali jumlah responden lengkap.

Data foto bersifat personal. Pastikan penerima survei memiliki akses yang sesuai dan hanya bagikan gambar yang diperlukan. Tidak perlu mengumpulkan nama atau data pribadi responden.

Setelah jawaban diisi dalam CSV, jalankan `python scripts/summarize_survey.py path/ke/jawaban.csv`. Skrip memeriksa minimal lima responden dengan ID unik dan jawaban lengkap, lalu membuat `results/survey/suara.csv`. Jangan menjalankan ini dengan data contoh sebagai hasil tugas.

## Hasil yang terkumpul

File jawaban Google Form yang diberikan mahasiswa memuat lima respons lengkap. Mahasiswa mengonfirmasi bahwa kelimanya responden sungguhan dan gambar serta posisi A/B/C sesuai dengan kunci survei final. Salinan jawaban tanpa nama dan cap waktu tersedia di `results/survey/jawaban_anonim.csv`; file Excel asli tetap di luar repo. ID R01–R05 hanya menunjukkan urutan baris dan bukan nama responden.

Perhitungan berdasarkan kunci menghasilkan 45 suara: Telea 0, LaMa 28, dan MAT 17. Tabel `suara.csv`, `suara_per_kasus.csv`, dan `suara_per_rasio.csv` dapat dibuat ulang dari jawaban anonim dan kunci dengan perintah di atas. `python run_all.py` juga menghitung ulang ketiga tabel tersebut jika file jawaban anonim tersedia. Karena lima orang masing-masing menilai sembilan kasus terpilih, 45 suara bukan 45 responden independen dan hasil tidak mewakili seluruh dataset.

Riwayat kerja menunjukkan label gambar diperbesar dan deskripsi survei diperjelas pada saat periode pengumpulan respons. Mahasiswa mengonfirmasi bahwa isi gambar dan posisi A/B/C sesuai untuk seluruh respons; waktu penerapan setiap perubahan di Form tidak dapat dipastikan hanya dari file Excel ini.
