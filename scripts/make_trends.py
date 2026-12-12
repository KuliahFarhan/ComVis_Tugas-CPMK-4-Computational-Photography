"""Grafik rata-rata metrik wilayah mask berdasarkan rasio dan metode."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


def make_trends(output):
    with (output / "tables/metrics_summary.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.5))
    for ax, metric in zip(axes, ("psnr_mask", "ssim_mask", "lpips_mask")):
        for method in ("telea", "lama", "mat"):
            group = sorted((r for r in rows if r["method"] == method), key=lambda r: float(r["ratio"]))
            ax.plot([float(r["ratio"]) * 100 for r in group], [float(r[metric]) for r in group], marker="o", label=method)
        ax.set_xlabel("Luas mask (%)")
        ax.set_ylabel(metric)
        ax.set_xticks([10, 25, 40])
        ax.legend()
    fig.tight_layout()
    fig.savefig(output / "figures/metric_trends.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    make_trends(ROOT / "results")
