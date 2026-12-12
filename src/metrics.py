"""Metrik terhadap ground truth; mask regional harus berbentuk persegi padat."""
import numpy as np
import torch
from skimage.metrics import structural_similarity


class Evaluator:
    def __init__(self, device="cpu"):
        import lpips
        self.device = device
        self.lpips = lpips.LPIPS(net="alex").to(device).eval()

    def _scores(self, reference, output):
        diff = reference.astype(np.float64) - output.astype(np.float64)
        mse = np.mean(diff ** 2)
        psnr = float("inf") if mse == 0 else float(10 * np.log10(255 ** 2 / mse))
        ssim = float(structural_similarity(reference, output, channel_axis=2, data_range=255))
        def tensor(image):
            return torch.from_numpy(image.transpose(2, 0, 1).copy()).float().unsqueeze(0).to(self.device) / 127.5 - 1
        with torch.inference_mode():
            perceptual = float(self.lpips(tensor(reference), tensor(output)).item())
        return psnr, ssim, perceptual

    def evaluate(self, reference, output, mask):
        if reference.shape != output.shape or reference.shape[:2] != mask.shape:
            raise ValueError("Dimensi input metrik tidak sama")
        ys, xs = np.where(mask > 0)
        if len(ys) == 0:
            raise ValueError("Mask kosong")
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        if not np.all(mask[y0:y1, x0:x1] == 255):
            raise ValueError("Metrik regional hanya mendukung mask persegi padat")
        full = self._scores(reference, output)
        region = self._scores(reference[y0:y1, x0:x1], output[y0:y1, x0:x1])
        return dict(zip(("psnr_full", "ssim_full", "lpips_full", "psnr_mask", "ssim_mask", "lpips_mask"), (*full, *region)))
