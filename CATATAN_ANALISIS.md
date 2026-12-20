# Catatan Analisis Eksperimen

Dokumen ini memuat analisis eksperimen *image inpainting* pada 14 foto personal, *ablation study* radius Telea (`1, 3, 5, 7, 9` piksel pada mask 25%), hasil survei 5 responden pada 9 kasus terpilih, serta analisis 3 kasus gagal yang mewakili ketiga metode (Telea, MAT, dan LaMa). Seluruh angka merujuk langsung pada tabel di `results/tables/` dan `results/survey/`.

---

## 1. Ringkasan Data Eksperimen

### Metrik Rata-rata 14 Foto (`results/tables/metrics_summary.csv`)

`M` = wilayah mask (crop persegi); `F` = seluruh citra (`512 × 512`).

| Mask | Metode | PSNR M / F (dB) ↑ | SSIM M / F ↑ | LPIPS M / F ↓ | Waktu (s) |
|---|---|---:|---:|---:|---:|
| 10% | Telea | 15,72 / 25,71 | 0,446 / 0,944 | 0,649 / 0,082 | 0,011 |
| 10% | LaMa | 19,47 / 29,46 | 0,491 / 0,949 | 0,320 / 0,039 | 0,247 |
| 10% | MAT | 17,57 / 27,56 | 0,427 / 0,943 | 0,374 / 0,045 | 0,266 |
| 25% | Telea | 14,40 / 20,42 | 0,458 / 0,864 | 0,703 / 0,201 | 0,028 |
| 25% | LaMa | 17,88 / 23,90 | 0,511 / 0,877 | 0,388 / 0,107 | 0,232 |
| 25% | MAT | 15,81 / 21,83 | 0,408 / 0,852 | 0,448 / 0,127 | 0,253 |
| 40% | Telea | 14,10 / 18,07 | 0,482 / 0,791 | 0,738 / 0,325 | 0,043 |
| 40% | LaMa | 16,85 / 20,83 | 0,521 / 0,807 | 0,454 / 0,198 | 0,226 |
| 40% | MAT | 15,14 / 19,12 | 0,436 / 0,773 | 0,488 / 0,214 | 0,250 |

### Hasil Survei Subjektif (`results/survey/suara.csv` & `suara_per_rasio.csv`)

- **Total suara (5 responden × 9 kasus = 45 suara):** LaMa **28**, MAT **17**, Telea **0**.
- **Per rasio mask:**
  - 10% (3 kasus): LaMa 15, MAT 0, Telea 0
  - 25% (3 kasus): LaMa 4, MAT 11, Telea 0
  - 40% (3 kasus): LaMa 9, MAT 6, Telea 0

---

## 2. Analisis *Ablation Study* — Radius Telea (`results/tables/ablation.csv`)

Rata-rata 14 foto pada mask 25% untuk 5 nilai `inpaintRadius`:

| Radius (px) | PSNR Mask (dB) ↑ | SSIM Mask ↑ | LPIPS Mask ↓ | Waktu Rata-rata (s) |
|---:|---:|---:|---:|---:|
| 1 | 13,77 | 0,360 | 0,667 | 0,0091 |
| 3 | 14,40 | 0,458 | 0,703 | 0,0270 |
| 5 | 14,63 | 0,463 | 0,720 | 0,0646 |
| 7 | 14,72 | 0,466 | 0,729 | 0,1118 |
| 9 | 14,80 | 0,468 | 0,738 | 0,1853 |

### Interpretasi

- **Mekanisme teoritis:** Algoritma Telea (*Fast Marching Method* / FMM) mengisi piksel hilang menggunakan rata-rata terbobot dari piksel tetangga yang diketahui dalam jangkauan `inpaintRadius`. Semakin besar radius, semakin luas area tetangga yang dirata-ratakan.
- **Efek ke PSNR & SSIM (naik):** Perataan area yang lebih luas meredam lonjakan error piksel ekstrem (*outlier*), sehingga *Mean Squared Error* (MSE) turun (PSNR naik dari 13,77 ke 14,80 dB) dan kemiripan luminansi lokal membaik (SSIM naik dari 0,360 ke 0,468).
- **Efek ke LPIPS (memburuk):** Perataan berlebih (*over-smoothing*) menghilangkan detail frekuensi tinggi dan tepi tajam sehingga hasil semakin blur. Karena LPIPS mengukur jarak fitur perseptual berbasis jaringan deep learning yang sangat sensitif terhadap blur, skornya justru memburuk dari 0,667 menjadi 0,738.
- **Dampak ke waktu komputasi:** Waktu proses melonjak sekitar **20×** (dari ~0,0091 detik di radius 1 menjadi ~0,1853 detik di radius 9) karena jumlah piksel tetangga yang dievaluasi untuk setiap piksel mask bertambah secara kuadratik terhadap radius ($O(r^2)$).

---

## 3. Perbandingan Hipotesis dan Hasil (`HIPOTESIS.md`)

| Hipotesis | Status | Bukti Hasil & Penjelasan Teknis |
|---|---|---|
| **H1** — LaMa & MAT lebih baik dari Telea pada mask 25% dan 40% | **Sebagian terbukti** | PSNR mask dan LPIPS mask LaMa (17,88 dB / 0,388; 16,85 dB / 0,454) serta MAT (15,81 dB / 0,448; 15,14 dB / 0,488) jauh lebih baik dari Telea (14,40 dB / 0,703; 14,10 dB / 0,738), dan Telea mendapat 0 suara survei. Namun, SSIM mask MAT (0,408–0,436) lebih rendah dari Telea (0,446–0,482). Hal ini disebabkan *perception–distortion tradeoff*: MAT dilatih dengan *adversarial loss* yang menghasilkan tekstur tajam dan realistis tetapi tidak identik piksel-per-piksel dengan *ground truth*, sehingga dihukum oleh SSIM; sebaliknya blur halus Telea justru lebih "aman" bagi SSIM. |
| **H2** — MAT lebih realistis dari LaMa pada mask 40% & struktur kompleks | **Belum terbukti secara umum** | Secara rata-rata metrik pada mask 40%, LaMa unggul di PSNR (16,85 vs 15,14 dB), SSIM (0,521 vs 0,436), dan LPIPS (0,454 vs 0,488). Pada survei (`suara_per_rasio.csv`), MAT unggul di mask 25% (11 vs 4 suara), tetapi pada mask 40% LaMa tetap unggul (9 vs 6 suara). Pada mask 40% (misalnya `08_pintu_foto.jpg` dan `01_ac_foto.jpg`), MAT cenderung mengalami halusinasi struktur ketika konteks lokal yang hilang terlalu luas. |
| **H3** — Kualitas rata-rata turun saat mask membesar, penurunan terbesar di Telea | **Sebagian terbukti** | PSNR mask/full, SSIM full, dan LPIPS mask/full konsisten memburuk dari mask 10% ke 40% untuk ketiga metode. Namun, SSIM mask pada Telea (0,446 → 0,458 → 0,482) dan LaMa (0,491 → 0,511 → 0,521) justru sedikit naik. Penyebabnya: mask 10% umumnya tepat mengenai inti objek yang padat tepi/tekstur, sedangkan mask 40% meluas mencakup banyak area latar polos/homogen (dinding, lantai, meja) yang lebih mudah dicocokkan secara struktural oleh SSIM. |
| **H4** — Telea memiliki waktu pemrosesan paling singkat | **Terbukti** | Telea tercepat (0,011–0,043 detik di CPU), dibandingkan LaMa (0,226–0,247 detik di GPU RTX 3050 6 GB) dan MAT (0,250–0,266 detik di GPU RTX 3050 6 GB). Waktu Telea naik linear mengikuti luas mask karena FMM hanya memproses piksel di dalam mask, sedangkan LaMa dan MAT relatif konstan di semua rasio karena GPU selalu memproses tensor input berukuran tetap $512 \times 512$. |
| **H5** — Peningkatan radius Telea membantu sampai batas tertentu lalu berpotensi blur | **Terbukti** | Dari radius 1 ke 9 pada mask 25%, PSNR mask naik (13,77 → 14,80 dB) dan SSIM mask naik (0,360 → 0,468) karena perataan piksel, tetapi LPIPS mask memburuk (0,667 → 0,738) akibat blur dan waktu komputasi meningkat ~20× (0,0091 → 0,1853 detik). |

---

## 4. Tiga Kasus Gagal (Seimbang 3 Metode)

Pemilihan 3 kasus gagal mencakup masing-masing satu kasus dari **Telea**, **MAT**, dan **LaMa** agar karakteristik kegagalan setiap pendekatan dapat dibandingkan secara seimbang.

### Kasus 1 — Telea: Foto 12 (Kerikil/Batako), Mask 25%

- **Foto, metode, dan rasio:** `12_kerikil_batako_foto.jpg`, Telea, mask 25%
- **Hasil dan zoom:**
  - Prediksi: `results/predictions/12_kerikil_batako_foto_25_telea.png`
  - Grid perbandingan: `results/figures/12_kerikil_batako_foto_25.png`
  - Zoom area kritis: `results/figures/12_kerikil_batako_foto_25_zoom.png`
- **Metrik aktual:** PSNR mask `12,18 dB` (full `18,20 dB`) | SSIM mask `0,099` (full `0,773`) | LPIPS mask `0,869` (full `0,258`).
- **Gejala visual:** Tekstur kerikil berubah menjadi garis-garis kabur menyilang (artefak *streaking* berbentuk pola "X") tanpa detail butiran.
- **Penyebab berdasarkan teori:** Propagasi *Fast Marching Method* (FMM) berbasis gradien batas lokal hanya mengekstrapolasi warna dari tepi mask menuju pusat. Pada tekstur stokastik berfrekuensi tinggi seperti kerikil, informasi batas lokal tidak cukup untuk merekonstruksi bentuk butiran di bagian tengah area hilang.
- **Usulan perbaikan:** Menggunakan metode *patch-based synthesis* (seperti PatchMatch / *exemplar-based inpainting*) yang menyalin potongan tekstur utuh dari area sekitar, atau model deep learning dengan *global receptive field* (seperti FFC pada LaMa).

### Kasus 2 — MAT: Foto 14 (Kain Bermotif), Mask 25%

- **Foto, metode, dan rasio:** `14_kain_bermotif_foto.jpg`, MAT, mask 25%
- **Hasil dan zoom:**
  - Prediksi: `results/predictions/14_kain_bermotif_foto_25_mat.png`
  - Grid perbandingan: `results/figures/14_kain_bermotif_foto_25.png`
  - Zoom area kritis: `results/figures/14_kain_bermotif_foto_25_zoom.png`
- **Metrik aktual:** PSNR mask `14,19 dB` (full `20,21 dB`) | SSIM mask `0,320` (full `0,829`) | LPIPS mask `0,415` (full `0,119`).
- **Gejala visual:** Motif bunga dan lipatan kain terlihat pecah, tidak simetris, dan memunculkan artefak garis vertikal yang tidak wajar. (Gejala halusinasi serupa juga tampak pada `01_ac_foto.jpg` mask 10% dan `02_dompet_foto.jpg` mask 25%.)
- **Penyebab berdasarkan teori:** Terjadi *domain gap* pada bobot pretrained MAT (*Places 512* yang didominasi *scene* arsitektur/ruangan) terhadap objek *close-up* kain bermotif padat. Selain itu, sifat generatif (*adversarial loss*) MAT memaksakan detail tajam meskipun konteks lokal ambigu, sehingga memicu halusinasi tekstur.
- **Usulan perbaikan:** Melakukan *fine-tuning* pada dataset objek/tekstur *close-up*, atau menerapkan *edge/structure-guided inpainting* (memprediksi peta tepi/struktur terlebih dahulu sebelum mengisi tekstur).

### Kasus 3 — LaMa: Foto 01 (AC), Mask 40%

- **Foto, metode, dan rasio:** `01_ac_foto.jpg`, LaMa, mask 40%
- **Hasil dan zoom:**
  - Prediksi: `results/predictions/01_ac_foto_40_lama.png`
  - Grid perbandingan: `results/figures/01_ac_foto_40.png`
  - Zoom area kritis: `results/figures/01_ac_foto_40_zoom.png`
- **Metrik aktual:** PSNR mask `16,80 dB` (full `20,77 dB`) | SSIM mask `0,654` (full `0,861`) | LPIPS mask `0,378` (full `0,155`).
- **Gejala visual:** Seluruh unit AC hilang dan digantikan warna dinding polos yang sedikit kabur di sekitar batas teralis jendela.
- **Penyebab berdasarkan teori:** Arsitektur *Fast Fourier Convolution* (FFC) pada LaMa sangat kuat dalam meneruskan struktur latar belakang dan pola periodik, tetapi lemah dalam *semantic object synthesis* ketika objek utama hampir seluruhnya tertutup mask. Akibatnya, model memilih solusi paling aman secara global (*object removal* menjadi latar dinding polos).
- **Usulan perbaikan:** Jika tujuannya merekonstruksi objek yang hilang (bukan menghapus objek), gunakan model generatif berbasis *diffusion* (misalnya Stable Diffusion Inpainting) dengan panduan *text prompt* atau *semantic mask* agar model mengetahui objek apa yang harus digambar ulang.
