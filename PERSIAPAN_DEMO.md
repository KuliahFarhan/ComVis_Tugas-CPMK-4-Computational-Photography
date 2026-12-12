# Persiapan demo dan tanya jawab

## Sebelum demo

1. Pastikan environment, bobot LaMa dan MAT, dan bobot AlexNet LPIPS telah tersedia. Buka aplikasi dengan `streamlit run app.py --server.address 127.0.0.1`.
2. Siapkan gambar dan mask biner baru yang belum digunakan dalam eksperimen. Pastikan ukurannya sama; putih adalah area yang akan diisi.
3. Coba proses seluruh metode. Perubahan radius Telea dapat diuji secara langsung; ketiga model tidak perlu dilatih ulang.
4. Siapkan CLI sebagai cadangan, misalnya `python demo.py --image gambar_baru.png --mask mask_baru.png --method telea --radius 3 --output hasil.png`.
5. Ingat bahwa demo mengubah gambar menjadi 512 × 512. Gambar yang bukan persegi akan berubah rasio aspeknya.

## Alur demo yang bisa dilatih

1. Tunjukkan input dan mask dari dosen, periksa polaritas dan dimensi.
2. Pilih metode, jalankan, dan tunjukkan hasil serta waktu. Untuk membandingkan, pilih semua metode.
3. Ubah radius Telea bila diminta; jelaskan prediksi sebelum menjalankan ulang, kemudian bandingkan hasil secara visual.
4. Jelaskan kode yang diminta dengan membuka `src/pipeline.py` dan `src/masks.py`.

Metrik terhadap ground truth hanya bermakna jika gambar acuan utuh yang sesuai tersedia. Untuk input rusak dari dosen tanpa acuan, demo tetap dapat menghasilkan restorasi tanpa menghitung metrik.

## Pokok yang perlu dipahami

- **Mask:** 0 adalah piksel diketahui; 255 adalah area hilang. Ketiga metode menggunakan mask dan gambar berukuran sama.
- **Telea:** baseline klasik OpenCV; radius mengatur tetangga yang dipakai saat mengisi dari batas area rusak.
- **LaMa:** model pretrained dengan *Fast Fourier Convolution* untuk konteks luas.
- **MAT:** model pretrained dengan *mask-aware transformer*; implementasi IOPaint menggunakan bobot Places 512 dan konvensi mask internal yang dibalik oleh adapter-nya.
- **Metrik:** PSNR dan SSIM lebih tinggi berarti kemiripan terhadap acuan lebih besar; LPIPS lebih rendah berarti jarak perseptual lebih kecil. Skor tidak selalu sejalan dengan preferensi visual.
- **Wilayah:** skor seluruh gambar dipengaruhi area di luar mask; skor regional dihitung pada crop mask persegi.
- **Waktu:** hasil utama menggunakan median tiga inference setelah warm-up. Telea memakai CPU, sedangkan model deep dapat memakai GPU; loading bobot, evaluasi dan penyimpanan tidak termasuk.
- **Ablation:** lima radius dibandingkan pada mask 25% yang sama untuk tiap foto; grafik menampilkan rata-rata seluruh foto. Interpretasi harus dibuat mahasiswa dari hasil.

Pelajari juga `METODE.md` untuk dasar arsitektur dan loss pada paper. Jalankan sendiri alur serta kode ini sebelum demo. Hindari mengklaim hasil yang belum diperiksa atau menganggap satu model pasti unggul di semua gambar.
