"""Ablation radius Telea pada seluruh foto dengan mask 25% yang sama per foto."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageOps

from src.masks import square_mask


def run_ablation(files, positions, output, telea, evaluator):
    radii = (1, 3, 5, 7, 9)
    rows = []
    for path in files:
        with Image.open(path) as im:
            reference = np.asarray(ImageOps.exif_transpose(im).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS))
        mask = square_mask(512, 512, .25, center=positions[path.name[:2]])
        for radius in radii:
            prediction, seconds = telea.run(reference, mask, radius)
            if path == files[0]:
                Image.fromarray(prediction).save(output / "ablation" / f"radius_{radius}.png")
            rows.append({"image": path.name, "ratio": .25, "radius": radius, "seconds": seconds, **evaluator.evaluate(reference, prediction, mask)})
        print(f"Ablation {path.name} selesai", flush=True)
    with (output / "tables/ablation.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.5))
    for ax, metric in zip(axes, ("psnr_mask", "ssim_mask", "lpips_mask")):
        means = [np.mean([r[metric] for r in rows if r["radius"] == radius]) for radius in radii]
        ax.plot(radii, means, marker="o")
        ax.set_xlabel("Radius (piksel)")
        ax.set_ylabel(f"Rata-rata {metric}")
    fig.suptitle(f"Ablation Telea • {len(files)} foto • mask 25%")
    fig.tight_layout()
    fig.savefig(output / "ablation/metrics.png", dpi=150)
    plt.close(fig)
