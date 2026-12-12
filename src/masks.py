"""Pembuatan dan validasi mask: putih adalah area yang akan diisi."""
import math

import numpy as np


def square_mask(height: int, width: int, ratio: float, seed: int = 42, center: tuple[float, float] | None = None) -> np.ndarray:
    if height < 1 or width < 1 or not 0 < ratio < 1:
        raise ValueError("Ukuran gambar dan rasio mask tidak valid")
    side = round(math.sqrt(height * width * ratio))
    if side < 1 or side > min(height, width):
        raise ValueError("Mask persegi tidak muat dalam gambar")
    if center is None:
        rng = np.random.default_rng(seed)
        y = int(rng.integers(0, height - side + 1))
        x = int(rng.integers(0, width - side + 1))
    else:
        cx, cy = center
        if not (0 <= cx <= 1 and 0 <= cy <= 1):
            raise ValueError("Pusat mask harus dalam rentang 0–1")
        x = round(cx * width - side / 2)
        y = round(cy * height - side / 2)
        if x < 0 or y < 0 or x + side > width or y + side > height:
            raise ValueError("Mask pada pusat yang dipilih tidak muat")
    result = np.zeros((height, width), dtype=np.uint8)
    result[y:y + side, x:x + side] = 255
    return result


def validate_mask(mask: np.ndarray, shape: tuple[int, int]) -> np.ndarray:
    if mask.ndim != 2 or mask.shape != shape:
        raise ValueError("Mask harus grayscale dan berukuran sama dengan gambar")
    if not np.all(np.isin(mask, [0, 255])):
        raise ValueError("Mask harus biner: 0 = diketahui, 255 = hilang")
    if not np.any(mask) or np.all(mask):
        raise ValueError("Mask harus memiliki area hilang dan diketahui")
    return mask.astype(np.uint8)
