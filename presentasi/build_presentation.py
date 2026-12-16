"""Bangun presentasi CPMK 4 dari template, data eksperimen, dan screenshot lokal.

Analisis kasus gagal dan perbandingan hipotesis sengaja dibiarkan untuk mahasiswa.
"""
from collections import defaultdict
import csv
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches as BaseInches, Pt as BasePt

# Pertahankan proporsi desain pada template IF berukuran 20 × 11,25 inci.
def Inches(value):
    return BaseInches(value * 1.5)

def Pt(value):
    return BasePt(value * 1.5)

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
OUT = ROOT / "presentasi"
ASSETS = OUT / "assets"
TEMPLATE = WORKSPACE / "Template PPT IF.pptx"
NAVY = RGBColor(25, 48, 89)
BLUE = RGBColor(38, 83, 132)
ORANGE = RGBColor(244, 157, 39)
TEXT = RGBColor(44, 55, 70)
MUTED = RGBColor(103, 112, 124)
PALE = RGBColor(241, 245, 250)
WHITE = RGBColor(255, 255, 255)


def box(slide, x, y, w, h, fill=PALE, line=None, radius=True):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background() if line is None else None
    if line is not None:
        shape.line.color.rgb = line
    if radius:
        shape.adjustments[0] = .08
    return shape


def text(slide, value, x, y, w, h, size=18, color=TEXT, bold=False, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin=.02):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    for i, line in enumerate(value.split("\n")):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.text = line
        para.alignment = align
        para.space_after = Pt(3)
        for run in para.runs:
            run.font.name = "Arial"
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.color.rgb = color
    return shape


def picture(slide, path, x, y, w, h):
    with Image.open(path) as image:
        iw, ih = image.size
    scale = min(w / iw, h / ih)
    ww, hh = iw * scale, ih * scale
    return slide.shapes.add_picture(str(path), Inches(x + (w-ww)/2), Inches(y + (h-hh)/2), width=Inches(ww), height=Inches(hh))


def add_slide(prs, bg, title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[4])
    for placeholder in list(slide.shapes):
        placeholder._element.getparent().remove(placeholder._element)
    box(slide, 0, 0, 3.05, 1.0, fill=WHITE, radius=False)
    text(slide, title, .73, .32, 9.1, .55, 27, NAVY, True)
    if subtitle:
        text(slide, subtitle, .76, .91, 10.7, .31, 12, MUTED)
    text(slide, f"{len(prs.slides):02d}", 12.43, 7.12, .40, .22, 11, NAVY, True, PP_ALIGN.RIGHT)
    return slide


def real_photo(photo_id):
    matches = list((ROOT / "data/raw").glob(f"{photo_id:02d}_*_foto.jpg"))
    if len(matches) != 1:
        raise ValueError(f"Foto {photo_id} tidak unik")
    with Image.open(matches[0]) as im:
        return ImageOps.exif_transpose(im).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS), matches[0].stem


def pil_font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)


def make_collage():
    ids = [1, 4, 5, 6, 7, 8, 10, 12, 13, 14]
    canvas = Image.new("RGB", (1500, 640), "white")
    draw = ImageDraw.Draw(canvas)
    for i, n in enumerate(ids):
        im, _ = real_photo(n)
        x, y = (i % 5) * 300, (i // 5) * 320
        canvas.paste(im.resize((286, 286)), (x+7, y+24))
        draw.text((x+10, y), f"Foto {n:02d}", fill="#193059", font=pil_font(20))
    path = ASSETS / "kolase_data.png"
    canvas.save(path)
    return path


def make_proof(photo_id):
    source = next((ROOT / "data/raw").glob(f"{photo_id:02d}_*_pendamping.jpg"))
    path = ASSETS / f"frame_pendamping_{photo_id:02d}.png"
    with Image.open(source) as image:
        ImageOps.exif_transpose(image).convert("RGB").resize((900, 900), Image.Resampling.LANCZOS).save(path)
    return path


def image_case(photo_id, ratio, method=None, crop=False):
    ref, stem = real_photo(photo_id)
    base = f"{stem}_{ratio:02d}"
    with Image.open(ROOT / "results/masks" / f"{base}.png") as image:
        mask = image.convert("L")
    if method:
        with Image.open(ROOT / "results/predictions" / f"{base}_{method}.png") as image:
            result = image.convert("RGB").copy()
    else:
        result = ref.copy()
        result.paste((0, 0, 0), mask=mask)
    if crop:
        bbox = mask.getbbox()
        x0, y0, x1, y1 = bbox
        bbox = max(0,x0-22), max(0,y0-22), min(512,x1+22), min(512,y1+22)
        result = result.crop(bbox)
    return result


def make_visual_grid():
    examples = [(12, 25, "Kerikil • mask 25%"), (8, 40, "Pintu • mask 40%")]
    panel = 300
    canvas = Image.new("RGB", (panel * 5, 750), "white")
    draw = ImageDraw.Draw(canvas)
    labels = ["Input", "Telea", "LaMa", "MAT", "Ground truth"]
    for row, (ident, ratio, label) in enumerate(examples):
        y = row*375
        draw.text((8, y+3), label, fill="#193059", font=pil_font(23))
        ref, _ = real_photo(ident)
        images = [image_case(ident, ratio)] + [image_case(ident, ratio, m) for m in ("telea", "lama", "mat")] + [ref]
        for col, (name, im) in enumerate(zip(labels, images)):
            x=col*panel
            draw.text((x+5,y+33),name,fill="#193059",font=pil_font(20))
            canvas.paste(im.resize((290,290)), (x+5,y+60))
    path = ASSETS / "perbandingan_visual.png"
    canvas.save(path)
    return path


def make_candidate(photo_id, ratio, method):
    canvas = Image.new("RGB", (1100, 545), "white")
    draw = ImageDraw.Draw(canvas)
    ims=[image_case(photo_id, ratio, method), image_case(photo_id, ratio, method, crop=True)]
    for i,(caption,im) in enumerate(zip(("Hasil", "Zoom area mask"),ims)):
        draw.text((i*550+8,4),caption,fill="#193059",font=pil_font(28))
        canvas.paste(im.resize((500,500)),(i*550+8,40))
    path=ASSETS / f"kandidat_{photo_id:02d}_{ratio}_{method}.png"
    canvas.save(path)
    return path


def table(slide, rows, x, y, widths, row_h, font=15):
    for i, row in enumerate(rows):
        xx=x
        for j,(val,w) in enumerate(zip(row,widths)):
            fill=NAVY if i == 0 else (WHITE if i%2 else PALE)
            box(slide,xx,y+i*row_h,w,row_h,fill=fill,radius=False)
            text(slide,str(val),xx+.03,y+i*row_h+.015,w-.06,row_h-.03,font,WHITE if i==0 else TEXT,i==0,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
            xx+=w


def make_deck():
    ASSETS.mkdir(parents=True, exist_ok=True)
    prs=Presentation(str(TEMPLATE))
    common=None
    while len(prs.slides._sldIdLst):
        slide_id=prs.slides._sldIdLst[0]
        prs.part.drop_rel(slide_id.rId)
        prs.slides._sldIdLst.remove(slide_id)

    # 1 — cover menggunakan layout asli template IF.
    s=prs.slides.add_slide(prs.slide_layouts[1])
    for placeholder in list(s.shapes):
        placeholder._element.getparent().remove(placeholder._element)
    text(s,"TUGAS INDIVIDU • CPMK 4",.85,1.12,9,.40,18,BLUE,True)
    text(s,"COMPUTATIONAL\nPHOTOGRAPHY",.85,1.73,10.5,1.40,35,NAVY,True)
    text(s,"Image Inpainting: Telea, LaMa, dan MAT",.88,3.36,10.7,.55,23,BLUE,True)
    text(s,"EA234503 • VISI KOMPUTER",3.95,4.20,5.42,.35,16,NAVY,True,PP_ALIGN.CENTER)
    text(s,"Muhammad Farhan  |  5054241018",.90,5.30,10,.45,20,NAVY,True)
    text(s,"Dosen: Anny Yuniarti\nInstitut Teknologi Sepuluh Nopember  |  2026",.90,5.95,10,.75,15,TEXT)

    # 2 — assignment.
    s=add_slide(prs,common,"Penugasan berdasarkan NRP","Tiga digit terakhir 018 menentukan track, metode, dan variasi eksperimen.")
    for x,head,big,body in [(0.76,"D1 = 8","TRACK I","Genap → image inpainting"),(4.78,"D2 = 1","MODEL KETIGA","1 mod 3 = 1 → deep kedua"),(8.80,"D3 = 0","MASK PERSEGI","0 mod 3 = 0 → 10%, 25%, 40%")]:
        box(s,x,1.65,3.72,2.06); text(s,head,x+.20,1.87,3.3,.35,15,BLUE,True); text(s,big,x+.20,2.32,3.30,.55,22,NAVY,True); text(s,body,x+.20,2.98,3.30,.48,15,TEXT)
    text(s,"Metode yang diuji",.86,4.30,3.0,.35,17,NAVY,True)
    for i,method in enumerate(["Telea • klasik", "LaMa • pretrained", "MAT • pretrained"]):
        box(s,.84+i*4.03,4.78,3.78,.88,fill=WHITE,line=RGBColor(215,224,234)); text(s,method,1.0+i*4.03,4.97,3.45,.35,17,NAVY,True,PP_ALIGN.CENTER)
    text(s,"Persentase mask merujuk pada luas citra, bukan panjang sisinya.",.87,6.34,10.5,.36,15,MUTED)

    # 3 — real data.
    s=add_slide(prs,common,"Data personal","14 foto utama + 14 frame pendamping NRP dan tanggal; file asli disimpan dengan EXIF.")
    picture(s,make_collage(),.70,1.35,8.8,4.43)
    picture(s,make_proof(4),9.77,1.60,2.55,2.55)
    text(s,"Contoh frame pendamping",9.63,4.22,2.9,.45,13,NAVY,True,PP_ALIGN.CENTER)
    text(s,"10 dari 14 foto ditampilkan\n\nTekstur: kerikil, karpet, kain\n\nStruktur: kusen pintu",9.63,4.75,2.9,1.45,14,TEXT)
    text(s,"Mask 40% pada foto pintu memotong kusen; area kerikil dan kain menjadi contoh tekstur.",.82,6.38,10.6,.42,14,MUTED)

    # 4 — supplied hypotheses; no post-hoc judgement.
    s=add_slide(prs,common,"Hipotesis awal","Ditulis sebelum eksperimen • 12 Desember 2026 • commit 619b4cc")
    hypotheses=[("H1","LaMa dan MAT diperkirakan lebih baik daripada Telea pada mask 25% dan 40%."),("H2","MAT diperkirakan lebih realistis pada mask 40% dan struktur kompleks."),("H3","Kualitas diperkirakan turun saat mask membesar; penurunan terbesar pada Telea."),("H4","Telea diperkirakan memiliki waktu proses rata-rata paling singkat."),("H5","Radius Telea dapat membantu hingga batas tertentu; radius besar berpotensi blur.")]
    for i,(tag,body) in enumerate(hypotheses):
        y=1.42+i*.93; box(s,.81,y,.70,.66,fill=NAVY); text(s,tag,.81,y+.14,.70,.35,16,WHITE,True,PP_ALIGN.CENTER)
        text(s,body,1.70,y+.08,10.6,.64,17,TEXT)
    text(s,"Hipotesis adalah prediksi, bukan hasil eksperimen.",.85,6.35,10.8,.36,14,MUTED)

    # Pengantar tiga metode, ditambahkan atas permintaan mahasiswa.
    s=add_slide(prs,common,"Apa itu Telea, LaMa, dan MAT?","Ketiganya mengisi kembali area yang ditutup mask menggunakan informasi citra yang tersedia.")
    methods_intro=[
        ("TELEA", "Metode klasik", "Mengisi piksel dari tepi area hilang menuju bagian dalam dengan informasi piksel tetangga."),
        ("LaMa", "Model deep learning", "Menggunakan Fast Fourier Convolution untuk memanfaatkan konteks citra yang luas dalam pengisian."),
        ("MAT", "Model deep learning", "Menggunakan mask-aware attention untuk menghubungkan informasi dari area citra yang masih valid."),
    ]
    for i,(name,kind,description) in enumerate(methods_intro):
        x=.80+i*4.02
        box(s,x,1.60,3.75,3.35)
        text(s,name,x+.20,1.88,3.35,.48,23,NAVY,True)
        text(s,kind,x+.20,2.48,3.35,.36,14,BLUE,True)
        text(s,description,x+.20,3.02,3.35,1.72,16,TEXT)
    text(s,"Input yang sama → proses dengan tiga metode → bandingkan hasil restorasi.",.90,5.65,11.5,.72,17,NAVY,True,PP_ALIGN.CENTER)

    # 6 — theory.
    s=add_slide(prs,common,"Arsitektur dan loss model","Model deep menggunakan bobot pretrained; tidak ada pelatihan ulang pada proyek ini.")
    methods=[("TELEA","Klasik • OpenCV","Mengisi dari batas mask\nmenggunakan tetangga lokal.\nParameter: inpaintRadius."),("LaMa","Deep • FFC","Fast Fourier Convolution\nmembantu menangkap konteks\nluas pada citra."),("MAT","Deep • transformer","Mask-aware attention\nmemanfaatkan token yang\nmasih valid di sekitar area hilang.")]
    for i,(title,sub,body) in enumerate(methods):
        x=.77+i*4.04; box(s,x,1.55,3.75,2.75); text(s,title,x+.18,1.76,3.38,.46,23,NAVY,True); text(s,sub,x+.18,2.30,3.40,.3,13,BLUE,True); text(s,body,x+.18,2.74,3.38,1.25,16,TEXT)
    box(s,.82,4.62,11.8,1.20,fill=WHITE,line=RGBColor(215,224,234)); text(s,"DESAIN LOSS PADA PAPER",1.02,4.79,3.5,.28,13,BLUE,True); text(s,"LaMa: adversarial + perceptual ber-receptive-field luas.   MAT: adversarial + perceptual.\nEksperimen ini tidak mengubah loss; ablation hanya pada radius Telea.",1.02,5.14,11.2,.55,14,TEXT)

    # 6 — genuine Streamlit capture.
    s=add_slide(prs,common,"Pipeline dan aplikasi Streamlit","Satu pipeline dipakai oleh demo, aplikasi interaktif, dan eksperimen batch.")
    picture(s,ASSETS/"streamlit_demo.png",.77,1.30,7.18,5.55)
    text(s,"1  Masukan gambar + mask",8.12,1.82,4.0,.45,17,NAVY,True)
    text(s,"2  Pilih Telea / LaMa / MAT",8.12,2.58,4.0,.45,17,NAVY,True)
    text(s,"3  Proses, lihat output + zoom",8.12,3.34,4.0,.45,17,NAVY,True)
    text(s,"4  Unduh hasil; metrik jika ada acuan",8.12,4.10,4.0,.75,16,NAVY,True)
    text(s,"Contoh tangkapan aplikasi aktual: kerikil dengan mask 25%. Waktu pada layar adalah satu kali demo.",8.12,5.35,4.10,1.0,14,MUTED)

    # 7 — metrics for full and mask; exact values from CSV.
    s=add_slide(prs,common,"Hasil kuantitatif","Rata-rata 14 foto per kombinasi • M = wilayah mask • F = seluruh citra")
    with (ROOT/"results/tables/metrics_summary.csv").open(encoding="utf-8",newline="") as f: metrics=list(csv.DictReader(f))
    rows=[["Mask", "Metode", "PSNR dB M/F ↑", "SSIM M/F ↑", "LPIPS M/F ↓", "Waktu (s)"]]
    for r in metrics:
        rows.append([f"{round(float(r['ratio'])*100)}%",r['method'].upper(),f"{float(r['psnr_mask']):.2f} / {float(r['psnr_full']):.2f}",f"{float(r['ssim_mask']):.3f} / {float(r['ssim_full']):.3f}",f"{float(r['lpips_mask']):.3f} / {float(r['lpips_full']):.3f}",f"{float(r['seconds']):.3f}"])
    table(s,rows,.75,1.43,[1.00,1.40,2.57,2.57,2.57,1.60],.49,14)
    text(s,"Waktu: rata-rata dari median 3 inference per citra setelah warm-up. Telea CPU; LaMa/MAT GPU RTX 3050 6 GB.",.84,6.53,11.2,.47,12,MUTED)

    # 8 — output montage.
    s=add_slide(prs,common,"Hasil kualitatif","Contoh aktual: input, tiga restorasi, dan foto asli sebagai ground truth.")
    picture(s,make_visual_grid(),.73,1.35,11.83,5.45)

    # 9 — evidence, not interpretation.
    s=add_slide(prs,common,"Ablation radius Telea","14 foto • mask 25% • radius 1, 3, 5, 7, 9 piksel")
    picture(s,ROOT/"results/ablation/metrics.png",.75,1.55,11.75,3.75)
    box(s,.86,5.62,11.55,.90,fill=RGBColor(255,248,231),line=RGBColor(239,199,133))
    text(s,"Interpretasi grafik dan alasan perubahan metrik: [isi sendiri setelah meninjau hasil]",1.05,5.86,11.12,.43,16,NAVY,True)

    # 10 — user must author the comparison.
    s=add_slide(prs,common,"Hipotesis dan hasil","Bagian analisis harus ditulis sendiri oleh mahasiswa sesuai ketentuan tugas.")
    rows=[["Hipotesis","Prediksi awal","Bukti dan alasan — isi sendiri"],["H1","LaMa/MAT vs Telea","[data dan interpretasi]"],["H2","MAT pada struktur kompleks","[data dan interpretasi]"],["H3","Pengaruh luas mask","[data dan interpretasi]"],["H4","Waktu proses","[data dan interpretasi]"],["H5","Radius Telea","[data dan interpretasi]"]]
    table(s,rows,.85,1.68,[1.38,4.10,6.24],.74,16)
    text(s,"Rujukan: HIPOTESIS.md, tabel metrik, grafik ablation, dan hasil survei.",.90,6.54,11.15,.35,13,MUTED)

    # 11 and 12 — candidate screenshots only, user writes analysis.
    s=add_slide(prs,common,"Kasus untuk analisis mandiri (1/2)","Contoh hasil aktual untuk ditinjau; mahasiswa memilih dan menulis kasus gagal sendiri.")
    for x,ident,ratio,method in [(.78,13,40,'telea'),(6.82,14,25,'mat')]:
        text(s,f"Foto {ident:02d} • mask {ratio}% • {method.upper()}",x,1.40,5.65,.35,16,NAVY,True)
        picture(s,make_candidate(ident,ratio,method),x,1.78,5.55,2.75)
        box(s,x,4.70,5.55,1.46,fill=RGBColor(255,248,231),line=RGBColor(239,199,133))
        text(s,"Pengamatan: [isi sendiri]\nPenyebab teori: [isi sendiri]\nUsulan perbaikan: [isi sendiri]",x+.14,4.87,5.25,1.15,15,TEXT)

    s=add_slide(prs,common,"Kasus untuk analisis mandiri (2/2)","Lengkapi minimal tiga kasus gagal aktual dengan bukti visual, penyebab, dan perbaikan.")
    text(s,"Foto 12 • kerikil • mask 25% • TELEA",.85,1.42,6.1,.4,16,NAVY,True)
    picture(s,make_candidate(12,25,'telea'),.82,1.92,6.10,3.40)
    box(s,7.32,1.90,5.05,3.80,fill=RGBColor(255,248,231),line=RGBColor(239,199,133))
    text(s,"PENGAMATAN\n[isi sendiri]\n\nPENYEBAB BERDASARKAN TEORI\n[isi sendiri]\n\nUSULAN PERBAIKAN\n[isi sendiri]",7.52,2.13,4.62,3.25,15,TEXT)
    text(s,"Mahasiswa dapat mengganti contoh ini dengan hasil lain yang dipilih sendiri.",.90,6.20,10.5,.37,13,MUTED)

    # 13 — survey and AI.
    s=add_slide(prs,common,"Survei dan deklarasi AI","5 responden × 9 kasus = 45 pilihan • kasus dipilih sengaja, bukan sampel acak.")
    text(s,"PILIHAN PALING REALISTIS",.89,1.48,5.2,.34,15,BLUE,True)
    for i,(name,count) in enumerate([('Telea',0),('LaMa',28),('MAT',17)]):
        y=2.05+i*.83; text(s,name,.95,y,1.2,.39,17,NAVY,True); box(s,2.25,y+.02,3.0,.28,fill=RGBColor(228,234,241),radius=False)
        if count: box(s,2.25,y+.02,3.0*count/45,.28,fill=ORANGE if name=='LaMa' else BLUE,radius=False)
        text(s,f"{count} suara",5.40,y-.02,1.52,.36,15,TEXT,True)
    text(s,"45 pilihan berasal dari 5 orang; kasus 2 dan 9 menggunakan foto yang sama dengan mask berbeda.",.94,5.06,5.95,1.04,14,MUTED)
    box(s,7.16,1.47,5.12,4.68,fill=PALE)
    text(s,"PENGGUNAAN AI",7.40,1.72,4.6,.4,18,NAVY,True)
    text(s,"• Membantu kode, pemahaman, dokumentasi, dan draf presentasi.\n\n• Contoh koreksi: pusat mask semula bergeser; diperbaiki setelah pratinjau.\n\n• Detail penggunaan: AI_DECLARATION.md.\n\n• Perbandingan hipotesis dan analisis kasus gagal diisi mahasiswa.",7.40,2.25,4.60,3.60,15,TEXT)

    # 14 — factual closing and sources, no AI-authored comparison.
    s=add_slide(prs,common,"Penutup dan referensi","Ringkasan fakta eksperimen; kesimpulan akhir dilengkapi mahasiswa.")
    text(s,"14 FOTO",.88,1.57,3.1,.50,25,NAVY,True); text(s,"126 OUTPUT",4.28,1.57,3.4,.50,25,NAVY,True); text(s,"5 RESPONDEN",8.17,1.57,3.7,.50,25,NAVY,True)
    text(s,"3 metode × 3 rasio",4.30,2.14,3.6,.40,14,MUTED); text(s,"9 kasus dipilih",8.20,2.14,3.3,.40,14,MUTED)
    box(s,.87,2.86,11.38,.87,fill=RGBColor(255,248,231),line=RGBColor(239,199,133)); text(s,"Kesimpulan dan refleksi pribadi: [isi sendiri setelah analisis]",1.05,3.09,10.9,.40,16,NAVY,True)
    text(s,"REFERENSI UTAMA",.90,4.17,5,.35,15,BLUE,True)
    text(s,"[1] Suvorov dkk., LaMa, WACV 2022.  arxiv.org/abs/2109.07161\n[2] Li dkk., MAT, CVPR 2022.  arxiv.org/abs/2203.15270\n[3] OpenCV, Image Inpainting.  docs.opencv.org/4.x/df/d3d/tutorial_py_inpainting.html\n[4] Dataset, hasil dan kode: repositori proyek CPMK 4.",.92,4.67,10.8,1.76,15,TEXT)
    text(s,"Gunakan foto personal dengan izin yang sesuai dan lindungi metadata lokasi saat berbagi.",.94,6.65,10.8,.28,12,MUTED)

    output=OUT/"PPT_CPMK4_Image_Inpainting_Farhan_DRAFT.pptx"
    prs.save(output)
    print(f"{len(prs.slides)} slides: {output}")


if __name__ == "__main__":
    make_deck()
