"""Siapkan gambar survei anonim dan kunci metode; tidak membuat jawaban."""
import csv
import itertools
import random
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
CASES = [("01", 10), ("12", 25), ("13", 40), ("08", 40), ("14", 25), ("11", 10)]


def main():
    survey = RESULTS / "survey"
    survey.mkdir(parents=True, exist_ok=True)
    key = []
    # Enam permutasi yang mungkin digunakan satu kali agar setiap metode
    # muncul dua kali pada tiap posisi A, B, dan C.
    orders = list(itertools.permutations(("telea", "lama", "mat")))
    random.Random(20261212).shuffle(orders)
    for index, (photo_id, ratio) in enumerate(CASES, 1):
        photos = list((ROOT / "data/raw").glob(f"{photo_id}_*_foto.jpg"))
        if len(photos) != 1:
            raise ValueError(f"Foto {photo_id} tidak ditemukan atau tidak unik")
        stem = f"{photos[0].stem}_{ratio:02d}"
        with Image.open(photos[0]) as im:
            ref = np.asarray(ImageOps.exif_transpose(im).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS))
        mask = np.asarray(Image.open(RESULTS / "masks" / f"{stem}.png").convert("L"))
        masked = ref.copy()
        masked[mask > 0] = 0
        methods = orders[index - 1]
        canvas = Image.new("RGB", (4 * 300, 330), "white")
        draw = ImageDraw.Draw(canvas)
        canvas.paste(Image.fromarray(masked).resize((300, 300)), (0, 30))
        draw.text((8, 8), "Input", fill="black")
        for j, method in enumerate(methods):
            label = "ABC"[j]
            draw.text(((j + 1) * 300 + 8, 8), label, fill="black")
            with Image.open(RESULTS / "predictions" / f"{stem}_{method}.png") as image:
                canvas.paste(image.convert("RGB").resize((300, 300)), ((j + 1) * 300, 30))
            key.append({"kasus": index, "label": label, "metode": method, "foto": photos[0].name, "rasio": ratio})
        canvas.save(survey / f"kasus_{index:02d}.png")
    with (survey / "kunci_jangan_bagikan.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=key[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(key)
    with (survey / "template_jawaban.csv").open("w", encoding="utf-8", newline="") as file:
        csv.writer(file, lineterminator="\n").writerow(["responden_id"] + [f"kasus_{i:02d}" for i in range(1, len(CASES) + 1)])
    instructions = ("Untuk setiap gambar kasus, pilih satu hasil A, B, atau C yang paling realistis dan menyatu dengan area sekitarnya. "
                    "Input menunjukkan area hitam yang diisi. Catat satu jawaban untuk setiap kasus dan kirim kepada penyelenggara.\n")
    with zipfile.ZipFile(survey / "untuk_responden.zip", "w", compression=zipfile.ZIP_DEFLATED) as archive:
        def add(name, content):
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, content)
        add("PETUNJUK.txt", instructions.encode("utf-8"))
        for index in range(1, len(CASES) + 1):
            name = f"kasus_{index:02d}.png"
            add(name, (survey / name).read_bytes())
    print(f"{len(CASES)} kasus anonim, kunci, dan template tersimpan di {survey}")


if __name__ == "__main__":
    main()
