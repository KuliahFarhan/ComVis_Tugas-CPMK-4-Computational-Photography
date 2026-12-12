"""Demo: menerima citra dan mask, lalu menyimpan hasil restorasi."""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

from src.pipeline import Inpainter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image", required=True, type=Path)
    parser.add_argument("--mask", required=True, type=Path, help="Mask biner: putih = area hilang")
    parser.add_argument("--method", required=True, choices=["telea", "lama", "mat"])
    parser.add_argument("--radius", type=float, default=3)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--output", type=Path, default=Path("output.png"))
    args = parser.parse_args()
    with Image.open(args.image) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
    with Image.open(args.mask) as source:
        mask = ImageOps.exif_transpose(source).convert("L")
    if image.size != mask.size:
        parser.error("Dimensi citra dan mask harus sama")
    if not set(np.unique(np.asarray(mask))).issubset({0, 255}):
        parser.error("Mask harus biner dengan nilai 0 dan 255")
    image = np.asarray(image.resize((512, 512), Image.Resampling.LANCZOS))
    mask = np.asarray(mask.resize((512, 512), Image.Resampling.NEAREST))
    model = Inpainter(args.method, args.device)
    output, seconds = model.run(image, mask, args.radius)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(output).save(args.output)
    print(f"{args.method} | perangkat={model.device} | proses={seconds:.3f} detik | {args.output}")


if __name__ == "__main__":
    main()
