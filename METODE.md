# Catatan belajar metode dan evaluasi

Dokumen ini menjelaskan dasar metode dari sumber aslinya untuk dipelajari sebelum demo. Uraian teori bukan analisis hasil dataset pribadi; kemampuan menjelaskan kode dan hasil tetap menjadi tanggung jawab mahasiswa.

## Telea

Telea adalah metode inpainting klasik yang mengisi wilayah hilang mulai dari batas area diketahui. Di proyek ini digunakan `cv2.inpaint(..., cv2.INPAINT_TELEA)` dengan radius sebagai parameter jarak tetangga. Metode ini tidak mempelajari makna objek dari dataset. Pengaruh radius pada hasil harus diamati dari eksperimen, bukan disimpulkan hanya dari nilainya.

## LaMa

LaMa menggunakan jaringan inpainting dengan *Fast Fourier Convolution* (FFC), yang memungkinkan cabang global menerima informasi dari kawasan gambar yang luas. Paper menjelaskan pelatihan dengan mask besar dan gabungan loss: adversarial, *high receptive field perceptual loss*, feature matching pada fitur discriminator, dan regularisasi R1. Secara teori, komponen perseptual memberi sinyal kesesuaian fitur dan struktur, sedangkan adversarial mendorong detail yang tampak alami. Ini adalah penjelasan rancangan pelatihan pada paper, bukan hasil uji loss dalam proyek ini.

## MAT

MAT menggabungkan transformer dan convolution. *Mask-aware attention* menggunakan informasi dari token yang masih valid untuk membantu mengisi wilayah hilang. Paper menjelaskan adversarial loss pada kedua tahap generasi, perceptual loss pada fitur tingkat tinggi VGG-19, dan regularisasi R1. Paper membahas risiko hasil rata-rata yang kabur pada loss piksel dan keterbatasan korelasi metrik piksel dengan persepsi manusia. Karena itu, proyek tetap menggunakan metrik yang diminta dosen sekaligus perbandingan visual dan penilaian responden.

## Batas eksperimen ini

- LaMa dan MAT menggunakan bobot pretrained; proyek ini **tidak melatih ulang model atau mengubah desain loss**. Ablation yang dilakukan hanya mengubah radius Telea, sehingga tidak boleh diklaim sebagai ablation loss.
- Area di luar mask dipertahankan dari input pada ketiga metode. Skor seluruh citra dapat tampak lebih baik karena mencakup area yang tidak berubah; tinjau juga skor wilayah mask.
- Output yang terlihat realistis belum tentu sama dengan konten asli yang terhapus. Interpretasi perlu mempertimbangkan PSNR/SSIM, LPIPS, visualisasi, dan hasil survei.
- Waktu utama adalah median tiga inference setelah dua warm-up. Telea berjalan pada CPU dan model deep pada GPU ketika CUDA dipilih; waktu tidak termasuk pemuatan bobot, perhitungan metrik, maupun penyimpanan.

## Referensi

- Suvorov dkk., [Resolution-robust Large Mask Inpainting with Fourier Convolutions](https://openaccess.thecvf.com/content/WACV2022/html/Suvorov_Resolution-Robust_Large_Mask_Inpainting_With_Fourier_Convolutions_WACV_2022_paper.html), WACV 2022.
- Li dkk., [MAT: Mask-Aware Transformer for Large Hole Image Inpainting](https://openaccess.thecvf.com/content/CVPR2022/html/Li_MAT_Mask-Aware_Transformer_for_Large_Hole_Image_Inpainting_CVPR_2022_paper.html), CVPR 2022.
- OpenCV, [inpainting documentation](https://docs.opencv.org/4.x/df/d3d/tutorial_py_inpainting.html).
