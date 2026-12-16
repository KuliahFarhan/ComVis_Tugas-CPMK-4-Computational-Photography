# Draf presentasi CPMK 4

`PPT_CPMK4_Image_Inpainting_Farhan_DRAFT.pptx` adalah draf 14 slide yang dapat diedit, dan PDF dengan nama yang sama adalah hasil ekspornya. Draf memakai latar dari template laporan penelitian ITS yang diberikan mahasiswa; instruksi tugas menyebut `IF_PPT_Template_1`, sehingga kesesuaian template perlu diperiksa dengan ketentuan kelas.

Mahasiswa perlu mengisi sendiri bagian interpretasi ablation (slide 9), perbandingan hipotesis dan hasil (slide 10), analisis minimal tiga kasus gagal (slide 11–12), dan kesimpulan akhir (slide 14). Gambar pada slide 11–12 adalah contoh untuk ditinjau; mahasiswa boleh memilih hasil lain. Setelah mengedit PPTX, ekspor ulang PDF agar versinya sama.

Tangkapan layar di `assets/streamlit_demo.png` dibuat dari aplikasi lokal menggunakan foto kerikil dan mask 25%. Angka waktu pada tangkapan adalah satu kali demo, sedangkan tabel eksperimen memakai rata-rata median tiga inference per citra.

Skrip `build_presentation.py` membangun ulang draf dari file hasil di repo, aset screenshot, dan template yang berada di folder induk workspace. Skrip memerlukan `python-pptx==1.0.2` dan Pillow. Menjalankan skrip akan menimpa PPTX draf dengan versi awal; simpan salinan terlebih dahulu jika draf sudah diedit. Ekspor PDF dilakukan melalui PowerPoint.
