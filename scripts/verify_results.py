"""Periksa kelengkapan dan konsistensi hasil eksperimen utama."""
import csv
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps
from skimage.metrics import peak_signal_noise_ratio, structural_similarity

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def main():
    with (RESULTS / "tables/metrics_per_image.csv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    photos = sorted((ROOT / "data/raw").glob("*_foto.jpg"))
    expected = {(p.name, ratio, method) for p in photos for ratio in (0.1, 0.25, 0.4) for method in ("telea", "lama", "mat")}
    actual = [(r["image"], float(r["ratio_target"]), r["method"]) for r in rows]
    if len(actual) != len(set(actual)) or set(actual) != expected:
        raise ValueError("Kombinasi hasil tidak lengkap atau duplikat")
    refs = {}
    for row in rows:
        photo = row["image"]
        if photo not in refs:
            with Image.open(ROOT / "data/raw" / photo) as im:
                refs[photo] = np.asarray(ImageOps.exif_transpose(im).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS))
        ref = refs[photo]
        stem = f"{Path(photo).stem}_{int(float(row['ratio_target']) * 100):02d}"
        with Image.open(RESULTS / "masks" / f"{stem}.png") as im:
            mask = np.asarray(im.convert("L"))
        with Image.open(RESULTS / "predictions" / f"{stem}_{row['method']}.png") as im:
            result = np.asarray(im.convert("RGB"))
        if not np.array_equal(ref[mask == 0], result[mask == 0]):
            raise ValueError(f"Area di luar mask berubah: {stem} {row['method']}")
        if not np.isclose((mask > 0).mean(), float(row["ratio_actual"])):
            raise ValueError(f"Rasio mask tidak cocok: {stem}")
        yy, xx = np.where(mask > 0)
        crop = np.s_[yy.min():yy.max()+1, xx.min():xx.max()+1]
        for suffix, a, b in (("full", ref, result), ("mask", ref[crop], result[crop])):
            psnr = peak_signal_noise_ratio(a, b, data_range=255)
            ssim = structural_similarity(a, b, data_range=255, channel_axis=2)
            if not np.isclose(psnr, float(row[f"psnr_{suffix}"]), rtol=1e-6):
                raise ValueError(f"PSNR tidak cocok: {stem} {row['method']}")
            if not np.isclose(ssim, float(row[f"ssim_{suffix}"]), rtol=1e-6):
                raise ValueError(f"SSIM tidak cocok: {stem} {row['method']}")
        timings = [float(row[f"seconds_run_{i}"]) for i in (1, 2, 3)]
        if not np.isclose(np.median(timings), float(row["seconds"])):
            raise ValueError(f"Median waktu tidak cocok: {stem}")
    print(f"Lolos: {len(photos)} foto, {len(rows)} kombinasi, PSNR/SSIM, rasio mask, waktu, dan area luar mask.")
    print("Jumlah per metode:", dict(Counter(r["method"] for r in rows)))
    print("LPIPS dan analisis visual perlu ditinjau terpisah.")


if __name__ == "__main__":
    main()
