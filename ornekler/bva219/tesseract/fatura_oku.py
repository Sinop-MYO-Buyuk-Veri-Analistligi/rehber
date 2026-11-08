"""BVA219 · Faturadan alan çıkarma: Tesseract OCR (açık kaynak) + kural tabanlı ayrıştırma.

Kurulum: Tesseract programı ve Türkçe dil paketi (Ubuntu: apt install tesseract-ocr tesseract-ocr-tur;
Windows: UB Mannheim kurulum paketi) + pip install pytesseract pillow
Çalıştırma (depo kök klasöründen):  python ornekler/bva219/tesseract/fatura_oku.py
"""

import json
import re
from difflib import SequenceMatcher

import pytesseract
from PIL import Image

# %% 1) OCR: görüntüden metne (Türkçe dil modeli; --psm 6 = tek düzenli metin bloğu)
metin = pytesseract.image_to_string(Image.open("ornekler/bva219/ornek_fatura.png"), lang="tur", config="--psm 6")
print("--- OCR çıktısı (ilk 6 satır) ---")
print("\n".join(metin.strip().splitlines()[:6]))

# %% 2) Doğruluk: gerçek metinle karakter benzerliği
dogru = open("ornekler/bva219/ornek_fatura_dogru_metin.txt", encoding="utf-8").read()
benzerlik = SequenceMatcher(None, " ".join(dogru.split()), " ".join(metin.split())).ratio()
print(f"\nKarakter düzeyinde benzerlik: %{100 * benzerlik:.1f}")

# %% 3) Ayrıştırma: düzenli ifadelerle (regex) alanları çek ve JSON'a dönüştür
def bul(desen: str):
    eslesme = re.search(desen, metin, flags=re.IGNORECASE)
    return eslesme.group(1).strip() if eslesme else None

alanlar = {
    "fatura_no": bul(r"Fatura\s*No\s*[:;]\s*([A-Z0-9]+)"),
    "tarih": bul(r"Tarih[i]?\s*[:;]\s*(\d{2}[./]\d{2}[./]\d{4})"),
    "musteri": bul(r"M[uü]şteri\s*[:;]\s*(M\d{4})"),
    "genel_toplam_tl": bul(r"GENEL\s*TOPLAM\s*[:;]\s*([\d.,]+)"),
}
print("\nÇıkarılan alanlar:", json.dumps(alanlar, ensure_ascii=False))
eksik = [k for k, v in alanlar.items() if v is None]
print("Eksik alan yok, otomatik işlenebilir." if not eksik else f"İnsan kontrolüne gönder: {eksik}")
