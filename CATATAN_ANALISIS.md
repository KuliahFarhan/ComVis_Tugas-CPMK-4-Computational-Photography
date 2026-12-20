# Catatan Analisis Eksperimen

Dokumen ini merangkum perbandingan hipotesis awal (`HIPOTESIS.md`) terhadap hasil eksperimen pada 14 foto personal, hasil *ablation study* radius Telea, hasil survei 5 responden, serta analisis minimal tiga kasus gagal. Seluruh angka merujuk langsung pada tabel di `results/tables/` dan `results/survey/`.

> **Catatan progres:** Kerangka dan poin inti di bawah diselaraskan dengan analisis yang telah dimasukkan mahasiswa pada draf presentasi (`presentasi/PPT_CPMK4_Image_Inpainting_Farhan_DRAFT.pptx`). Bagian bertanda `[Lengkapi sendiri]` disiapkan untuk pendalaman alasan teknis dan teori oleh mahasiswa.

---

## 1. Perbandingan Hipotesis dan Hasil

Ringkasan metrik rata-rata 14 foto (wilayah mask `M` dan seluruh citra `F`) dari `results/tables/metrics_summary.csv`:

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

Survei 5 responden pada 9 kasus terpilih (45 suara total, `results/survey/suara.csv` & `suara_per_rasio.csv`):
- Total suara: **LaMa = 28**, **MAT = 17**, **Telea = 0**.
- Per rasio: 10% (LaMa 15, MAT 0, Telea 0), 25% (LaMa 4, MAT 11, Telea 0), 40% (LaMa 9, MAT 6, Telea 0).

### Evaluasi H1–H5

| Hipotesis | Bukti hasil | Mendukung / tidak / sebagian | Alasan |
|---|---|---|---|
| **H1** (LaMa & MAT > Telea pada mask 25% dan 40%) | Pada mask 25% & 40%, PSNR mask dan LPIPS mask LaMa (17,88 dB / 0,388; 16,85 dB / 0,454) serta MAT (15,81 dB / 0,448; 15,14 dB / 0,488) lebih baik dari Telea (14,40 dB / 0,703; 14,10 dB / 0,738). Namun, SSIM mask MAT (0,408; 0,436) lebih rendah dari Telea (0,458; 0,482). Survei: Telea 0 suara. | **Sebagian** | LaMa unggul di semua metrik, sedangkan MAT unggul di PSNR & LPIPS namun lebih rendah di SSIM. `[Lengkapi sendiri: jelaskan mengapa model generatif seperti MAT bisa mendapat SSIM lebih rendah meski LPIPS lebih baik]` |
| **H2** (MAT lebih realistis dari LaMa pada mask 40% & struktur kompleks) | Pada mask 40%, LPIPS mask LaMa (0,454) lebih baik dari MAT (0,488), begitu juga PSNR & SSIM. Pada survei mask 40%, LaMa mendapat 9 suara vs MAT 6 suara (meski pada mask 25%, MAT unggul 11 vs 4). | **Tidak / Belum terbukti secara umum** | Secara rata-rata kuantitatif dan survei pada mask 40%, LaMa masih lebih unggul daripada MAT. `[Lengkapi sendiri: tambahkan pengamatan visual pada foto struktur kompleks seperti 08_pintu_foto.jpg mask 40% dan perbandingan dengan hasil survei 25%]` |
| **H3** (Kualitas turun saat mask membesar; penurunan terbesar di Telea) | PSNR mask/full, SSIM full, dan LPIPS mask/full ketiganya memburuk dari 10% ke 40%. Namun, SSIM mask pada Telea (0,446 → 0,458 → 0,482) dan LaMa (0,491 → 0,511 → 0,521) tidak turun, justru sedikit naik. | **Sebagian** | Sebagian besar metrik (PSNR dan LPIPS) turun saat mask membesar, tetapi SSIM regional tidak selalu menurun. `[Lengkapi sendiri: jelaskan mengapa SSIM mask dapat meningkat saat ukuran crop mask membesar]` |
| **H4** (Telea memiliki waktu pemrosesan paling singkat) | Rata-rata median waktu Telea 0,011–0,043 s (CPU), jauh lebih singkat dari LaMa 0,226–0,247 s (GPU RTX 3050 6 GB) dan MAT 0,250–0,266 s (GPU RTX 3050 6 GB). | **Mendukung** | Telea jauh lebih cepat meskipun berjalan di CPU, sedangkan LaMa dan MAT memakai GPU (perbedaan perangkat perlu dicatat). `[Lengkapi sendiri: tambahkan pengamatan bahwa waktu Telea meningkat seiring luas mask, sedangkan LaMa/MAT relatif stabil]` |
| **H5** (Radius Telea membantu sampai batas tertentu, lalu berpotensi blur) | Ablation mask 25% pada 14 foto (`results/tables/ablation.csv`): r=1 (PSNR 13,77; SSIM 0,360; LPIPS 0,667; 0,0091 s), r=3 (14,40; 0,458; 0,703; 0,0270 s), r=5 (14,63; 0,463; 0,720; 0,0646 s), r=7 (14,72; 0,466; 0,729; 0,1118 s), r=9 (14,80; 0,468; 0,738; 0,1853 s). | **Mendukung (sebagian metrik)** | Radius lebih besar meningkatkan PSNR dan SSIM mask, tetapi LPIPS memburuk (indikasi efek blur/hilangnya detail) dan waktu proses meningkat drastis (~20× dari r=1 ke r=9). `[Lengkapi sendiri: jelaskan trade-off blur vs error piksel secara teori]` |

---

## 2. Tiga Kasus Gagal

### Kasus 1 — Foto 13 (Karpet), Telea, Mask 40%

- **Foto, metode, dan rasio:** `13_karpet_foto.jpg`, Telea, mask 40%
- **Hasil dan zoom:**
  - Prediksi: `results/predictions/13_karpet_foto_40_telea.png`
  - Grid perbandingan: `results/figures/13_karpet_foto_40.png`
  - Zoom area kritis: `results/figures/13_karpet_foto_40_zoom.png`
- **Metrik aktual:** PSNR mask `13,80 dB` (full `17,77 dB`), SSIM mask `0,093` (full `0,632`), LPIPS mask `0,913` (full `0,416`).
- **Pengamatan:** Pola tekstur karpet yang halus dan berulang berubah menjadi garis-garis kabur (*smearing*/blur) di dalam area mask.
- **Penyebab berdasarkan teori:** Telea hanya melihat dan merambatkan informasi warna dari area tepi terdekat di sekitar mask, tanpa memahami pola tekstur global. `[Lengkapi sendiri: hubungkan dengan mekanisme Fast Marching Method & gradien lokal pada Telea]`
- **Usulan perbaikan:** Menggunakan metode deep learning dengan konteks luas seperti LaMa atau MAT. `[Lengkapi sendiri: tambahkan usulan teknis spesifik selain ganti metode]`

### Kasus 2 — Foto 14 (Kain Bermotif), MAT, Mask 25%

- **Foto, metode, dan rasio:** `14_kain_bermotif_foto.jpg`, MAT, mask 25%
- **Hasil dan zoom:**
  - Prediksi: `results/predictions/14_kain_bermotif_foto_25_mat.png`
  - Grid perbandingan: `results/figures/14_kain_bermotif_foto_25.png`
  - Zoom area kritis: `results/figures/14_kain_bermotif_foto_25_zoom.png`
- **Metrik aktual:** PSNR mask `14,19 dB` (full `20,21 dB`), SSIM mask `0,320` (full `0,829`), LPIPS mask `0,415` (full `0,119`).
- **Pengamatan:** Motif kain dan alur lipatan pada area restorasi terlihat tidak rapi dan kurang menyatu secara konsisten dengan motif aslinya.
- **Penyebab berdasarkan teori:** Pola motif kain yang rapat dan berlipat sulit ditebak secara konsisten. `[Lengkapi sendiri: hubungkan dengan domain gap bobot pretrained Places 512 dan perilaku mask-aware attention / adversarial generation pada MAT]`
- **Usulan perbaikan:** Mencoba metode lain (misalnya LaMa) atau memperkecil area mask. `[Lengkapi sendiri: tambahkan usulan teknis seperti fine-tuning domain tekstur/kain]`

### Kasus 3 — Foto 12 (Kerikil/Batako), Telea, Mask 25%

- **Foto, metode, dan rasio:** `12_kerikil_batako_foto.jpg`, Telea, mask 25%
- **Hasil dan zoom:**
  - Prediksi: `results/predictions/12_kerikil_batako_foto_25_telea.png`
  - Grid perbandingan: `results/figures/12_kerikil_batako_foto_25.png`
  - Zoom area kritis: `results/figures/12_kerikil_batako_foto_25_zoom.png`
- **Metrik aktual:** PSNR mask `12,18 dB` (full `18,20 dB`), SSIM mask `0,099` (full `0,773`), LPIPS mask `0,869` (full `0,258`).
- **Pengamatan:** Tekstur butiran kerikil yang acak dan berfrekuensi tinggi hilang, berubah menjadi tarikan garis kabur yang rata.
- **Penyebab berdasarkan teori:** Bentuk dan tekstur kerikil yang acak sulit ditebak hanya dari piksel tetangga di tepi mask. `[Lengkapi sendiri: hubungkan dengan keterbatasan difusi/propagasi lokal Telea pada tekstur stokastik frekuensi tinggi]`
- **Usulan perbaikan:** Membandingkan dengan LaMa atau MAT pada gambar yang sama. `[Lengkapi sendiri: tambahkan usulan teknis seperti patch-based texture synthesis atau model dengan global receptive field]`
