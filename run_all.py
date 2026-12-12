"""Jalankan eksperimen utama dan ablation Telea dari data/raw/."""
import argparse
import csv
import json
from pathlib import Path
import platform

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageOps, ImageDraw
import torch

from src.masks import square_mask
from src.metrics import Evaluator
from src.pipeline import Inpainter

ROOT = Path(__file__).resolve().parent
RATIOS = (0.10, 0.25, 0.40)
METHODS = ("telea", "lama", "mat")


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def grid(images, names, path):
    canvas = Image.new("RGB", (256 * len(images), 282), "white")
    draw = ImageDraw.Draw(canvas)
    for i, (image, name) in enumerate(zip(images, names)):
        canvas.paste(Image.fromarray(image).resize((256, 256)), (256 * i, 26))
        draw.text((256 * i + 5, 5), name, fill="black")
    canvas.save(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data/raw")
    parser.add_argument("--limit", type=int, help="Batasi jumlah foto untuk uji teknis, bukan eksperimen utama")
    parser.add_argument("--positions", type=Path, default=ROOT / "data/mask_positions.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    files = sorted(args.data_dir.glob("*_foto.jpg"))
    if args.limit is not None:
        if args.limit < 1:
            parser.error("--limit harus positif")
        files = files[:args.limit]
    elif len(files) < 10:
        raise SystemExit("Minimal 10 foto utama dibutuhkan di data/raw/")
    if not files:
        raise SystemExit("Tidak ada foto *_foto.jpg")
    if args.limit is not None and args.output.resolve() == (ROOT / "results").resolve():
        parser.error("Uji --limit harus memakai --output terpisah dari results/")
    with args.positions.open(encoding="utf-8", newline="") as file:
        positions = {r["id"]: (float(r["center_x"]), float(r["center_y"])) for r in csv.DictReader(file)}
    for path in files:
        if path.name[:2] not in positions:
            raise ValueError(f"Posisi mask belum tersedia untuk {path.name}")
        for ratio in RATIOS:
            square_mask(512, 512, ratio, center=positions[path.name[:2]])
    output = args.output
    for folder in ("predictions", "masks", "figures", "tables", "ablation"):
        (output / folder).mkdir(parents=True, exist_ok=True)
    torch.manual_seed(42)
    models = {name: Inpainter(name, args.device, seed=42) for name in METHODS}
    eval_device = models["lama"].device
    evaluator = Evaluator(eval_device)
    # Warm-up sintetis di luar pengukuran mengurangi dampak inisialisasi.
    warm_image = np.full((512, 512, 3), 127, dtype=np.uint8)
    warm_mask = square_mask(512, 512, .25, center=(.5, .5))
    for model in models.values():
        for _ in range(2):
            model.run(warm_image, warm_mask)
    rows = []
    for path in files:
        with Image.open(path) as im:
            reference = np.asarray(ImageOps.exif_transpose(im).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS))
        for ratio in RATIOS:
            mask = square_mask(512, 512, ratio, center=positions[path.name[:2]])
            name = f"{path.stem}_{int(ratio*100):02d}"
            Image.fromarray(mask).save(output / "masks" / f"{name}.png")
            masked = reference.copy()
            masked[mask > 0] = 0
            images, labels = [masked], ["Input"]
            for method, model in models.items():
                repetitions = [model.run(reference, mask) for _ in range(3)]
                prediction = repetitions[-1][0]
                seconds = float(np.median([item[1] for item in repetitions]))
                Image.fromarray(prediction).save(output / "predictions" / f"{name}_{method}.png")
                rows.append({"image": path.name, "ratio_target": ratio, "ratio_actual": float(np.mean(mask > 0)), "method": method, "device": model.device, "seconds": seconds, **{f"seconds_run_{i + 1}": item[1] for i, item in enumerate(repetitions)}, **evaluator.evaluate(reference, prediction, mask)})
                images.append(prediction)
                labels.append(method)
                print(name, method, f"{seconds:.3f}s", flush=True)
            images.append(reference)
            labels.append("Ground truth")
            grid(images, labels, output / "figures" / f"{name}.png")
            ys, xs = np.where(mask > 0)
            y0, y1 = max(0, ys.min()-16), min(512, ys.max()+17)
            x0, x1 = max(0, xs.min()-16), min(512, xs.max()+17)
            grid([im[y0:y1, x0:x1] for im in images], labels, output / "figures" / f"{name}_zoom.png")
    write_csv(output / "tables" / "metrics_per_image.csv", rows)
    summaries = []
    keys = ("psnr_full", "ssim_full", "lpips_full", "psnr_mask", "ssim_mask", "lpips_mask", "seconds")
    for ratio in RATIOS:
        for method in METHODS:
            group = [r for r in rows if r["ratio_target"] == ratio and r["method"] == method]
            summaries.append({"ratio": ratio, "method": method, "n": len(group), **{k: float(np.mean([r[k] for r in group])) for k in keys}})
    write_csv(output / "tables" / "metrics_summary.csv", summaries)
    from scripts.make_trends import make_trends
    make_trends(output)
    # Ablation menggunakan foto pertama dan mask 25% yang tetap.
    with Image.open(files[0]) as im:
        reference = np.asarray(ImageOps.exif_transpose(im).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS))
    mask = square_mask(512, 512, 0.25, center=positions[files[0].name[:2]])
    ablation = []
    for radius in (1, 3, 5, 7, 9):
        prediction, seconds = models["telea"].run(reference, mask, radius)
        Image.fromarray(prediction).save(output / "ablation" / f"radius_{radius}.png")
        ablation.append({"image": files[0].name, "ratio": 0.25, "radius": radius, "seconds": seconds, **evaluator.evaluate(reference, prediction, mask)})
    write_csv(output / "tables" / "ablation.csv", ablation)
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.5))
    for ax, metric in zip(axes, ("psnr_mask", "ssim_mask", "lpips_mask")):
        ax.plot([r["radius"] for r in ablation], [r[metric] for r in ablation], marker="o")
        ax.set_xlabel("Radius (piksel)")
        ax.set_ylabel(metric)
    fig.tight_layout()
    fig.savefig(output / "ablation" / "metrics.png", dpi=150)
    plt.close(fig)
    info = {"seed": 42, "input_size": [512, 512], "platform": platform.platform(), "torch": torch.__version__, "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None, "device": args.device, "timing": "median tiga inference setelah dua warm-up per metode; termasuk transfer tensor dan konversi output; tidak termasuk loading model, metrik dan penyimpanan", "lpips": "AlexNet; crop persegi mask untuk regional", "note": "Waktu proses bergantung pada perangkat dan beban sistem."}
    (output / "tables" / "environment.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    if args.limit is None and output.resolve() == (ROOT / "results").resolve():
        from scripts import prepare_survey, preview_masks
        preview_masks.main()
        prepare_survey.main()


if __name__ == "__main__":
    main()
