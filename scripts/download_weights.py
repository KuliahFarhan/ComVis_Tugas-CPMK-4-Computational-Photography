"""Unduh bobot inpainting dari sumber IOPaint dan verifikasi checksum."""
from pathlib import Path
import hashlib
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
MODELS = {
    "big-lama.pt": ("https://github.com/Sanster/models/releases/download/add_big_lama/big-lama.pt", "e3aa4aaa15225a33ec84f9f4bc47e500"),
    "Places_512_FullData_G.pth": ("https://github.com/Sanster/models/releases/download/add_mat/Places_512_FullData_G.pth", "8ca927835fa3f5e21d65ffcb165377ed"),
}


def md5(path):
    h = hashlib.md5()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    folder = ROOT / "weights"
    folder.mkdir(exist_ok=True)
    for name, (url, expected) in MODELS.items():
        path = folder / name
        if path.exists() and md5(path) == expected:
            print(f"Sudah tersedia dan valid: {path}")
            continue
        temporary = path.with_suffix(path.suffix + ".download")
        try:
            print(f"Mengunduh {name} ...", flush=True)
            urllib.request.urlretrieve(url, temporary)
            if md5(temporary) != expected:
                raise ValueError(f"Checksum tidak cocok: {name}")
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
        print(f"Terverifikasi: {path}")


if __name__ == "__main__":
    main()
