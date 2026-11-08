"""BVA118 · Aynı istem, Google Gemini API ile (Google Gen AI SDK).
# test: atla  (API anahtarı gerektirir; ücretsiz kotası olan bir katman bulunur)

Kurulum:   pip install google-genai
Ayarlar:   GEMINI_API_KEY  ve  GEMINI_MODEL  ortam değişkenleri
           (Anahtar: https://aistudio.google.com · Güncel model adları: https://ai.google.dev/gemini-api/docs/models)
Çalıştırma (depo kök klasöründen):  python ornekler/bva118/api/gemini_ornegi.py
"""

import os
from pathlib import Path

from google import genai

istem = Path("ornekler/bva118/istem.txt").read_text(encoding="utf-8")
veri = Path("ornekler/bva118/yorumlar_ornek.csv").read_text(encoding="utf-8")

istemci = genai.Client()  # Anahtar GEMINI_API_KEY ortam değişkeninden okunur
yanit = istemci.models.generate_content(
    model=os.environ["GEMINI_MODEL"],
    contents=f"{istem}\n\nVERİ (CSV):\n{veri}",
)
print(yanit.text)
