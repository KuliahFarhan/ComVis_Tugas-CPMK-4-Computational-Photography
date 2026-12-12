"""Inference tiga metode, dengan konvensi warna RGB dan mask putih = hilang."""
from pathlib import Path
import os
import time

import cv2
import numpy as np

from src.masks import validate_mask

ROOT = Path(__file__).resolve().parents[1]


class Inpainter:
    def __init__(self, method: str, device: str = "auto", seed: int = 42):
        self.method = method.lower()
        self.seed = seed
        self.device = "cpu"
        self.model = None
        if self.method not in {"telea", "lama", "mat"}:
            raise ValueError("Metode harus telea, lama, atau mat")
        if self.method == "telea":
            return
        import torch
        self.device = ("cuda" if torch.cuda.is_available() else "cpu") if device == "auto" else device
        if self.device == "cuda" and not torch.cuda.is_available():
            raise RuntimeError("CUDA diminta tetapi tidak tersedia")
        torch.manual_seed(seed)
        if self.method == "lama":
            path = ROOT / "weights" / "big-lama.pt"
            if not path.is_file():
                raise FileNotFoundError("Bobot LaMa belum ada; jalankan python scripts/download_weights.py")
            self.model = torch.jit.load(str(path), map_location=self.device).eval()
        else:
            path = ROOT / "weights" / "Places_512_FullData_G.pth"
            if not path.is_file():
                raise FileNotFoundError("Bobot MAT belum ada; jalankan python scripts/download_weights.py")
            os.environ["MAT_MODEL_URL"] = str(path)
            # IOPaint's package initializer imports every optional diffusion model.
            # Load its model package as a namespace so MAT needs only its own dependencies.
            import importlib
            import sys
            import types
            import iopaint
            if "iopaint.model" not in sys.modules:
                package = types.ModuleType("iopaint.model")
                package.__path__ = [str(Path(iopaint.__file__).parent / "model")]
                package.__package__ = "iopaint.model"
                sys.modules["iopaint.model"] = package
            MAT = importlib.import_module("iopaint.model.mat").MAT
            self.model = MAT(torch.device(self.device), no_half=(self.device == "cpu"))

    def run(self, image: np.ndarray, mask: np.ndarray, radius: float = 3.0):
        if image.dtype != np.uint8 or image.ndim != 3 or image.shape[2] != 3:
            raise ValueError("Gambar harus RGB uint8 dengan 3 kanal")
        mask = validate_mask(mask, image.shape[:2])
        if radius <= 0:
            raise ValueError("Radius harus positif")
        if self.method == "mat" and image.shape[:2] != (512, 512):
            raise ValueError("MAT menggunakan gambar 512 x 512 piksel")
        masked = image.copy()
        masked[mask > 0] = 0
        if self.method != "telea":
            import torch
            torch.manual_seed(self.seed)
            if self.device == "cuda":
                torch.cuda.synchronize()
        start = time.perf_counter()
        if self.method == "telea":
            prediction = cv2.inpaint(masked, mask, radius, cv2.INPAINT_TELEA)
        elif self.method == "lama":
            if image.shape[0] % 8 or image.shape[1] % 8:
                raise ValueError("Ukuran gambar LaMa harus kelipatan 8")
            x = torch.from_numpy(masked.transpose(2, 0, 1).copy()).float().unsqueeze(0).to(self.device) / 255
            m = torch.from_numpy((mask > 0).astype(np.float32)).unsqueeze(0).unsqueeze(0).to(self.device)
            with torch.inference_mode():
                prediction = self.model(x, m)[0].permute(1, 2, 0).clamp(0, 1).mul(255).byte().cpu().numpy()
        else:
            with torch.inference_mode():
                prediction = self.model.forward(masked, mask, None)[:, :, ::-1].copy()
        if self.method != "telea" and self.device == "cuda":
            torch.cuda.synchronize()
        elapsed = time.perf_counter() - start
        output = image.copy()
        output[mask > 0] = prediction[mask > 0]
        return output, elapsed
