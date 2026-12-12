"""Jalankan ulang ablation Telea tanpa mengulang eksperimen utama."""
import csv
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.ablation import run_ablation
from src.metrics import Evaluator
from src.pipeline import Inpainter


def main():
    with (ROOT / "data/mask_positions.csv").open(encoding="utf-8", newline="") as file:
        positions = {r["id"]: (float(r["center_x"]), float(r["center_y"])) for r in csv.DictReader(file)}
    files = sorted((ROOT / "data/raw").glob("*_foto.jpg"))
    output = ROOT / "results"
    for name in ("tables", "ablation"):
        (output / name).mkdir(parents=True, exist_ok=True)
    evaluator = Evaluator("cuda" if torch.cuda.is_available() else "cpu")
    run_ablation(files, positions, output, Inpainter("telea"), evaluator)


if __name__ == "__main__":
    main()
