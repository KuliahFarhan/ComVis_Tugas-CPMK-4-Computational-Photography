"""Buat pratinjau posisi mask untuk pemeriksaan sebelum eksperimen."""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.masks import square_mask


def main():
    with (ROOT / "data/mask_positions.csv").open(encoding="utf-8", newline="") as file:
        positions = {r["id"]: (float(r["center_x"]), float(r["center_y"])) for r in csv.DictReader(file)}
    photos = sorted((ROOT / "data/raw").glob("*_foto.jpg"))
    canvas = Image.new("RGB", (768, len(photos) * 280), "white")
    draw = ImageDraw.Draw(canvas)
    for row, path in enumerate(photos):
        with Image.open(path) as source:
            photo = np.asarray(ImageOps.exif_transpose(source).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS))
        for col, ratio in enumerate((0.1, 0.25, 0.4)):
            mask = square_mask(512, 512, ratio, center=positions[path.name[:2]])
            overlay = photo.copy()
            overlay[mask > 0] = (photo[mask > 0] * .35 + np.array([255, 40, 40]) * .65).astype(np.uint8)
            x, y = col * 256, row * 280
            draw.text((x + 5, y + 5), f"{path.name[:2]} {int(ratio * 100)}%", fill="black")
            canvas.paste(Image.fromarray(overlay).resize((256, 256)), (x, y + 24))
    output = ROOT / "results/mask_review.jpg"
    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output, quality=88)
    print(output)


if __name__ == "__main__":
    main()
