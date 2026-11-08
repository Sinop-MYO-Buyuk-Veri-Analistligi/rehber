"""BVA219 · OCR alıştırması için sentetik bir fatura görseli üretir (gerçek bir belge değildir).

Çalıştırma (depo kök klasöründen):  python ornekler/bva219/fatura_gorseli_uret.py
Çıktı: ornekler/bva219/ornek_fatura.png, ornek_fatura_dogru_metin.txt ve docs/assets/gorseller/bva219_fatura.png
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SATIRLAR = [
    ("KARADENİZ TİCARET A.Ş. (ÖRNEK)", 30, True),
    ("Sinop Merkez / SİNOP · Vergi No: 0000000000", 20, False),
    ("", 14, False),
    ("SATIŞ FATURASI", 26, True),
    ("Fatura No: KT2025000417", 21, False),
    ("Fatura Tarihi: 14.11.2025", 21, False),
    ("Müşteri: M0417", 21, False),
    ("", 14, False),
    ("Ürün                          Adet    Tutar (TL)", 20, True),
    ("Fındık Ezmesi 350 g              2        330,00", 20, False),
    ("Organik Çay 500 g                1        210,00", 20, False),
    ("Kablosuz Kulaklık                1      1.450,00", 20, False),
    ("", 14, False),
    ("Ara Toplam:  1.990,00 TL", 21, False),
    ("KDV (%20):     398,00 TL", 21, False),
    ("GENEL TOPLAM: 2.388,00 TL", 24, True),
]


def font(boyut: int, kalin: bool) -> ImageFont.FreeTypeFont:
    yol = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono" + ("-Bold" if kalin else "") + ".ttf"
    try:
        return ImageFont.truetype(yol, boyut)
    except OSError:                       # Windows/macOS'ta DejaVu yoksa varsayılan yazı tipi
        return ImageFont.load_default(boyut)


gorsel = Image.new("L", (900, 680), color=255)
ciz = ImageDraw.Draw(gorsel)
y = 30
for metin, boyut, kalin in SATIRLAR:
    ciz.text((40, y), metin, fill=0, font=font(boyut, kalin))
    y += boyut + 16
gorsel = gorsel.rotate(0.8, expand=False, fillcolor=255).filter(ImageFilter.GaussianBlur(0.6))  # taranmış belge etkisi
klasor = Path("ornekler/bva219")
gorsel.save(klasor / "ornek_fatura.png")
gorsel.save("docs/assets/gorseller/bva219_fatura.png")       # rehber sayfasında göstermek için
(klasor / "ornek_fatura_dogru_metin.txt").write_text(
    "\n".join(m for m, _, _ in SATIRLAR if m), encoding="utf-8")
print("Oluşturuldu:", klasor / "ornek_fatura.png")
