"""Aplikasi lokal untuk demo Telea, LaMa, dan MAT."""
import hashlib
import io

import numpy as np
from PIL import Image, ImageOps
import streamlit as st

from src.masks import square_mask, validate_mask
from src.pipeline import Inpainter


@st.cache_resource
def load_model(method, device):
    return Inpainter(method, device)


@st.cache_resource
def load_evaluator(device):
    from src.metrics import Evaluator
    return Evaluator(device)


def decode_image(data, mode):
    with Image.open(io.BytesIO(data)) as image:
        return ImageOps.exif_transpose(image).convert(mode)


def png_bytes(image):
    buffer = io.BytesIO()
    Image.fromarray(image).save(buffer, format="PNG")
    return buffer.getvalue()


def main():
    st.set_page_config(page_title="Image Inpainting Studio", layout="wide")
    st.title("Image Inpainting Studio")
    st.write("Isi area gambar yang ditandai, lalu bandingkan Telea, LaMa, dan MAT.")
    st.caption("Pemrosesan lokal • putih = area hilang • output 512 × 512 piksel")
    uploaded = st.file_uploader("Pilih gambar", type=["png", "jpg", "jpeg"])
    if uploaded is None:
        st.info("Unggah gambar untuk memulai.")
        return
    try:
        original = decode_image(uploaded.getvalue(), "RGB")
    except Exception as exc:
        st.error(f"Gambar tidak dapat dibaca: {exc}")
        return

    with st.sidebar:
        st.header("Pengaturan")
        mode = st.radio("Mask", ["Buat persegi", "Unggah mask"])
        if mode == "Buat persegi":
            ratio = st.selectbox("Luas mask", [10, 25, 40], index=1)
            cx = st.slider("Pusat horizontal (%)", 32, 68, 50)
            cy = st.slider("Pusat vertikal (%)", 32, 68, 50)
            mask_file = None
        else:
            mask_file = st.file_uploader("Unggah mask biner PNG", type=["png"])
        method = st.selectbox("Metode", ["Bandingkan semua", "Telea", "LaMa", "MAT"])
        radius = st.slider("Radius Telea (piksel)", 1, 15, 3)
        device = st.selectbox("Perangkat model deep", ["auto", "cuda", "cpu"])
        ground_truth = st.radio("Acuan metrik", ["Tidak ada", "Gambar masukan adalah foto utuh", "Unggah foto acuan"])
        reference_file = st.file_uploader("Foto acuan utuh", type=["png", "jpg", "jpeg"]) if ground_truth == "Unggah foto acuan" else None

    if mode == "Unggah mask" and mask_file is None:
        st.info("Unggah mask berukuran sama dengan gambar.")
        return
    if mode == "Unggah mask":
        try:
            source_mask = decode_image(mask_file.getvalue(), "L")
        except Exception as exc:
            st.error(f"Mask tidak dapat dibaca: {exc}")
            return
        if source_mask.size != original.size:
            st.error("Dimensi mask harus sama dengan gambar sebelum diubah ukurannya.")
            return
        source_array = np.asarray(source_mask)
        if not np.all(np.isin(source_array, [0, 255])):
            st.error("Mask harus biner: hanya nilai 0 dan 255, tanpa gradasi.")
            return
        mask = np.asarray(source_mask.resize((512, 512), Image.Resampling.NEAREST))
    else:
        mask = square_mask(512, 512, ratio / 100, center=(cx / 100, cy / 100))
    image = np.asarray(original.resize((512, 512), Image.Resampling.LANCZOS))
    reference = None
    if ground_truth == "Gambar masukan adalah foto utuh":
        reference = image
    elif ground_truth == "Unggah foto acuan":
        if reference_file is None:
            st.info("Unggah foto acuan utuh untuk menghitung metrik.")
            return
        try:
            reference_image = decode_image(reference_file.getvalue(), "RGB")
        except Exception as exc:
            st.error(f"Foto acuan tidak dapat dibaca: {exc}")
            return
        if reference_image.size != original.size:
            st.error("Dimensi foto acuan harus sama dengan gambar masukan.")
            return
        reference = np.asarray(reference_image.resize((512, 512), Image.Resampling.LANCZOS))
    try:
        validate_mask(mask, image.shape[:2])
    except ValueError as exc:
        st.error(str(exc))
        return
    if reference is not None and np.any(reference[mask == 0] != image[mask == 0]):
        st.warning("Foto acuan berbeda dari masukan di luar mask. Pastikan keduanya benar-benar sepadan sebelum memakai metrik.")
    if original.width != original.height:
        st.warning("Gambar nonpersegi diubah menjadi 512 × 512 sehingga rasio aspek berubah.")
    preview = image.copy()
    preview[mask > 0] = 0
    a, b = st.columns(2)
    a.image(preview, caption="Input yang dimask", use_container_width=True)
    b.image(mask, caption=f"Mask • luas aktual {(mask > 0).mean():.2%}", use_container_width=True)

    signature = hashlib.sha256(image.tobytes() + mask.tobytes() + (reference.tobytes() if reference is not None else b"") + str((method, radius, device, ground_truth)).encode()).hexdigest()
    if st.button("Jalankan inpainting", type="primary"):
        outputs = {}
        selected = ["telea", "lama", "mat"] if method == "Bandingkan semua" else [method.lower()]
        try:
            with st.spinner("Menyiapkan model dan memproses gambar..."):
                for name in selected:
                    model = load_model(name, device)
                    result, seconds = model.run(image, mask, radius)
                    outputs[name] = (result, seconds, model.device)
            st.session_state["outputs"] = outputs
            st.session_state["signature"] = signature
        except Exception as exc:
            st.session_state.pop("outputs", None)
            st.error(f"Proses gagal: {exc}")
            return
    if st.session_state.get("signature") != signature:
        return
    outputs = st.session_state.get("outputs", {})
    st.subheader("Hasil")
    columns = st.columns(len(outputs))
    for column, (name, (result, seconds, used_device)) in zip(columns, outputs.items()):
        column.image(result, caption=f"{name.upper()} • {seconds:.3f} dtk • {used_device}", use_container_width=True)
        column.download_button(f"Unduh {name.upper()}", png_bytes(result), f"hasil_{name}.png", "image/png", key=f"download_{name}")
    ys, xs = np.where(mask > 0)
    y0, y1 = max(0, ys.min() - 16), min(512, ys.max() + 17)
    x0, x1 = max(0, xs.min() - 16), min(512, xs.max() + 17)
    st.subheader("Perbesaran area mask")
    columns = st.columns(len(outputs))
    for column, (name, (result, _, _)) in zip(columns, outputs.items()):
        column.image(result[y0:y1, x0:x1], caption=name.upper(), use_container_width=True)
    if reference is not None:
        try:
            eval_device = "cuda" if any(row[2] == "cuda" for row in outputs.values()) else "cpu"
            evaluator = load_evaluator(eval_device)
            metrics = [{"metode": name, **evaluator.evaluate(reference, result, mask)} for name, (result, _, _) in outputs.items()]
            st.subheader("Metrik terhadap foto utuh")
            st.dataframe(metrics, use_container_width=True, hide_index=True)
        except ValueError:
            st.info("Metrik regional tersedia untuk mask persegi padat; gunakan mask persegi untuk evaluasi.")
        except Exception as exc:
            st.error(f"Metrik tidak dapat dihitung: {exc}")


if __name__ == "__main__":
    main()
