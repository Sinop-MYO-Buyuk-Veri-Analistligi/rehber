"""BVA110 · Büyük dil modeliyle eğitim verisi olmadan (sıfır atış) duygu sınıflandırma.
# test: atla  (Bir LLM sunucusu veya API anahtarı gerektirir.)

Kod, "OpenAI uyumlu" Chat Completions arayüzünü kullanır. Bu arayüz OpenAI'ın yanı sıra
bilgisayarınızda çalışan Ollama gibi yerel sunucular ve birçok sağlayıcı tarafından desteklenir.

Seçenek A — Yerel ve ücretsiz (önerilen; veri bilgisayarınızdan çıkmaz, KVKK açısından güvenli):
    1) https://ollama.com adresinden Ollama'yı kurun.  2) ollama pull qwen2.5:7b
    3) pip install openai   4) python ornekler/bva110/llm/sifir_atis_siniflandirma.py
Seçenek B — Bulut API:
    LLM_BASE_URL, LLM_API_KEY ve LLM_MODEL ortam değişkenlerini sağlayıcınızın belgelerine göre ayarlayın.
"""

import os

import pandas as pd
from openai import OpenAI
from sklearn.metrics import classification_report

istemci = OpenAI(base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
                 api_key=os.getenv("LLM_API_KEY", "ollama"))
MODEL = os.getenv("LLM_MODEL", "qwen2.5:7b")

SISTEM = (
    "Sen bir e-ticaret yorum analistisin. Kullanıcının yazdığı Türkçe ürün yorumunu "
    "yalnızca şu üç etiketten biriyle sınıflandır: olumlu, nötr, olumsuz. "
    "Yorum hem olumlu hem olumsuz ifade içeriyorsa genel memnuniyete göre karar ver. "
    "Yanıt olarak SADECE etiketi yaz."
)
ORNEKLER = [  # az sayıda örnek (few-shot) modele görevi daha iyi anlatır
    {"role": "user", "content": "Ürün harika, kargo da hızlıydı."}, {"role": "assistant", "content": "olumlu"},
    {"role": "user", "content": "İdare eder, fiyatı biraz yüksek."}, {"role": "assistant", "content": "nötr"},
]


def siniflandir(yorum: str) -> str:
    yanit = istemci.chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "system", "content": SISTEM}, *ORNEKLER, {"role": "user", "content": yorum}],
    )
    metin = yanit.choices[0].message.content.strip().lower()
    for etiket in ("olumsuz", "olumlu", "nötr"):   # "olumsuz" önce aranır; "olumlu" ile karışmasın
        if etiket in metin:
            return etiket
    return "nötr"


# Maliyet ve süre için test kümesinden 60 yorumluk bir örneklem
test = pd.read_csv("ornekler/bva110/test_yorumlari.csv").sample(60, random_state=1)
test["tahmin"] = [siniflandir(y) for y in test["yorum"]]
print(classification_report(test["duygu"], test["tahmin"], digits=3, zero_division=0))
