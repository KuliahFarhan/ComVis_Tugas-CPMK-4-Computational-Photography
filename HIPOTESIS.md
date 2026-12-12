# Hipotesis Awal

- **Nama:** Muhammad Farhan
- **NRP:** 5054241018
- **Tanggal:** 12 Desember 2026
- **Topik:** Image inpainting pada variasi luas mask persegi

Dokumen ini berisi prediksi sebelum eksperimen utama, bukan hasil pengujian. Metode yang direncanakan adalah Telea, LaMa pretrained, dan MAT pretrained. MAT masih perlu diuji kompatibilitas dan kinerjanya pada perangkat yang tersedia.

## 1. Hipotesis

| ID | Hipotesis | Dasar pemikiran |
|---|---|---|
| H1 | LaMa dan MAT diperkirakan menghasilkan kualitas restorasi yang lebih baik daripada Telea, terutama pada mask 25% dan 40%. | Model deep learning dapat memanfaatkan konteks gambar yang lebih luas, sedangkan Telea mengisi area hilang menggunakan informasi di sekitar batas mask. |
| H2 | MAT diperkirakan menghasilkan restorasi yang lebih realistis daripada LaMa pada mask 40% yang memotong struktur kompleks. | *Mask-aware attention* memungkinkan MAT memanfaatkan informasi dari wilayah citra yang masih valid. Keunggulan atas LaMa tetap harus dibuktikan melalui eksperimen. |
| H3 | Semakin besar rasio mask, kualitas restorasi rata-rata ketiga metode diperkirakan menurun, dengan penurunan terbesar pada Telea. | Semakin luas area yang hilang, semakin sedikit informasi yang tersedia untuk rekonstruksi. |
| H4 | Telea diperkirakan memiliki waktu pemrosesan rata-rata paling singkat dibandingkan LaMa dan MAT. | Telea tidak membutuhkan inference jaringan deep learning. Perangkat dan batas waktu yang diukur tetap perlu dicatat. |
| H5 | Peningkatan radius Telea sampai batas tertentu diperkirakan dapat memperbaiki kontinuitas restorasi, tetapi radius yang terlalu besar berpotensi menyebabkan blur. | Radius menentukan cakupan tetangga piksel yang dipertimbangkan saat restorasi. |

H1–H4 digunakan pada eksperimen utama; H5 digunakan pada *ablation study*. Hipotesis ini dapat terbukti benar, sebagian benar, atau tidak didukung oleh hasil eksperimen.

## 2. Prediksi berdasarkan kondisi gambar

| Kondisi | Metode yang diperkirakan unggul | Alasan |
|---|---|---|
| Mask 10%, area sederhana | LaMa atau Telea | Informasi lokal relatif mencukupi. |
| Mask 25%, tekstur berulang | LaMa | *Fourier convolution* membantu memanfaatkan konteks luas. |
| Mask 40%, struktur kompleks | MAT | *Attention* memanfaatkan hubungan antarkawasan citra. |
| Tembok, keramik, atau pola berulang | LaMa | LaMa dirancang untuk memanfaatkan konteks luas, termasuk pada pola periodik. |
| Objek dengan bentuk kompleks | MAT | MAT memanfaatkan konteks nonlokal. |
| Kecepatan pemrosesan | Telea | Kompleksitas komputasi diperkirakan lebih rendah. |

Kedua model deep dirancang untuk menangani area hilang yang besar. Perbedaan arsitektur saja belum cukup untuk memastikan MAT akan mengungguli LaMa pada foto pribadi.

## 3. Rencana pengujian

| Hipotesis | Indikator |
|---|---|
| H1 | Bandingkan rata-rata PSNR, SSIM, dan LPIPS pada mask 25% dan 40%. |
| H2 | Periksa LPIPS, visualisasi struktur, serta suara responden pada kasus mask 40%. |
| H3 | Buat grafik perubahan metrik menurut rasio mask untuk setiap metode. |
| H4 | Bandingkan rata-rata waktu pemrosesan per citra dan catat perangkat yang digunakan. |
| H5 | Buat grafik metrik terhadap perubahan radius Telea. |

PSNR dan SSIM yang lebih tinggi serta LPIPS yang lebih rendah diharapkan menunjukkan kemiripan yang lebih baik terhadap foto acuan. Pengukuran dilakukan pada wilayah mask dan seluruh citra; hasil pada seluruh citra juga dipengaruhi oleh bagian yang tidak dimask. Penilaian realisme H2 juga menggunakan visualisasi dan penilaian responden.

Untuk ablation H5, nilai awal radius yang direncanakan adalah **1, 3, 5, 7, dan 9 piksel**. Foto, mask, resolusi, dan kondisi lain dijaga sama saat radius dibandingkan. Waktu pemrosesan perlu menggunakan batas pengukuran yang konsisten dan menyebutkan perangkat, termasuk jika Telea dijalankan pada CPU dan model deep pada GPU.

## 4. Ringkasan hipotesis utama

Metode image inpainting berbasis deep learning, yaitu LaMa dan MAT, diperkirakan mampu menghasilkan kualitas restorasi yang lebih baik dibandingkan metode klasik Telea, terutama pada citra dengan rasio mask yang besar dan struktur visual yang kompleks. LaMa diperkirakan unggul dalam merekonstruksi tekstur berulang, sedangkan MAT diperkirakan unggul dalam menghasilkan restorasi yang realistis pada area kehilangan yang luas. Peningkatan rasio mask diperkirakan menurunkan kualitas restorasi seluruh metode, dengan penurunan terbesar pada Telea. Meskipun demikian, Telea diperkirakan memiliki keunggulan dalam efisiensi waktu pemrosesan.

## Referensi

- Li dkk., [MAT: Mask-Aware Transformer for Large Hole Image Inpainting](https://arxiv.org/abs/2203.15270), CVPR 2022.
- Suvorov dkk., [Resolution-robust Large Mask Inpainting with Fourier Convolutions](https://arxiv.org/abs/2109.07161), WACV 2022.
