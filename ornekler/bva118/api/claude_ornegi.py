"""BVA118 · Aynı istem, Anthropic Claude API ile (Messages API).
# test: atla  (API anahtarı gerektirir; kullanım ücretlidir)

Kurulum:   pip install anthropic
Ayarlar:   ANTHROPIC_API_KEY  ve  CLAUDE_MODEL  ortam değişkenleri
           (Güncel model adları: https://docs.claude.com/en/docs/about-claude/models)
Çalıştırma (depo kök klasöründen):  python ornekler/bva118/api/claude_ornegi.py
"""

import os
from pathlib import Path

import anthropic

istem = Path("ornekler/bva118/istem.txt").read_text(encoding="utf-8")
veri = Path("ornekler/bva118/yorumlar_ornek.csv").read_text(encoding="utf-8")

istemci = anthropic.Anthropic()  # Anahtar ANTHROPIC_API_KEY ortam değişkeninden okunur
mesaj = istemci.messages.create(
    model=os.environ["CLAUDE_MODEL"],
    max_tokens=1500,
    messages=[{"role": "user", "content": f"{istem}\n\nVERİ (CSV):\n{veri}"}],
)
print(mesaj.content[0].text)
