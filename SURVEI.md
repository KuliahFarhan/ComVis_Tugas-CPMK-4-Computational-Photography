# Panduan penilaian subjektif

Setelah eksperimen utama selesai, jalankan `python scripts/prepare_survey.py`. Skrip membuat enam gambar kasus di `results/survey/`. Setiap kasus menampilkan input dan tiga hasil berlabel A, B, C. Enam kemungkinan urutan metode diacak secara deterministik dan digunakan masing-masing satu kali, sehingga setiap metode muncul dua kali pada tiap posisi.

## Instruksi untuk responden

Untuk setiap kasus, lihat area hitam pada gambar input, kemudian pilih satu hasil (A, B, atau C) yang menurut Anda paling realistis dan menyatu dengan bagian di sekitarnya. Jawab berdasarkan tampilan gambar; Anda tidak perlu mengetahui nama metodenya.

Minta minimal lima orang yang benar-benar menilai. Gunakan ID anonim seperti R01, R02, dan seterusnya. Setiap responden memberikan satu pilihan A/B/C untuk masing-masing dari enam kasus. Catat jawaban sebenarnya di salinan `template_jawaban.csv`; jangan mengisi jawaban perkiraan.

Bagikan `untuk_responden.zip`, yang hanya berisi enam gambar dan petunjuk, atau bagikan gambar beserta instruksi secara terpisah. **Jangan bagikan `kunci_jangan_bagikan.csv` sebelum penilaian selesai** karena berisi pemetaan label ke metode. Setelah semua jawaban terkumpul, gunakan kunci untuk menghitung jumlah suara per metode; jelaskan juga jumlah responden dan kasus. Karena setiap responden memberi enam suara, total suara adalah enam kali jumlah responden lengkap.

Data foto bersifat personal. Pastikan penerima survei memiliki akses yang sesuai dan hanya bagikan gambar yang diperlukan. Tidak perlu mengumpulkan nama atau data pribadi responden.

Setelah jawaban diisi dalam CSV, jalankan `python scripts/summarize_survey.py path/ke/jawaban.csv`. Skrip memeriksa minimal lima responden dengan ID unik dan jawaban lengkap, lalu membuat `results/survey/suara.csv`. Jangan menjalankan ini dengan data contoh sebagai hasil tugas.
