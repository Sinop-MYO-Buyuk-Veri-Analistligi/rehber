"""BVA118 · Aynı istem, OpenAI API ile (Responses API).
# test: atla  (API anahtarı gerektirir; kullanım ücretlidir)

Kurulum:   pip install openai
Ayarlar:   OPENAI_API_KEY  ve  OPENAI_MODEL  ortam değişkenleri
           (Güncel model adları: https://platform.openai.com/docs/models)
Çalıştırma (depo kök klasöründen):  python ornekler/bva118/api/openai_ornegi.py
"""

import os
from pathlib import Path

from openai import OpenAI

istem = Path("ornekler/bva118/istem.txt").read_text(encoding="utf-8")
veri = Path("ornekler/bva118/yorumlar_ornek.csv").read_text(encoding="utf-8")

istemci = OpenAI()  # Anahtar OPENAI_API_KEY ortam değişkeninden okunur; koda yazmayın!
yanit = istemci.responses.create(
    model=os.environ["OPENAI_MODEL"],
    input=f"{istem}\n\nVERİ (CSV):\n{veri}",
)
print(yanit.output_text)
