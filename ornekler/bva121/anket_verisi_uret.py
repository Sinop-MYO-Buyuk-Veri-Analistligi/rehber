"""BVA121 · Sentetik müşteri memnuniyeti anketi üretir (300 katılımcı).

Ölçek: 5 maddelik Likert (1 = Kesinlikle katılmıyorum ... 5 = Kesinlikle katılıyorum)
  m1 Ürünler açıklamalara uygundur.        m2 Kargo süresi beklentimi karşılar.
  m3 Fiyatlar kaliteye göre makuldür.      m4 Müşteri hizmetleri sorunumu çözer.
  m5 Genel olarak alışverişimden memnunum.
Çalıştırma (depo kök klasöründen):  python ornekler/bva121/anket_verisi_uret.py
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
N = 300
kanal = rng.choice(["Mobil", "Web", "Pazaryeri"], size=N, p=[0.45, 0.30, 0.25])
yas_grubu = rng.choice(["18-24", "25-34", "35-44", "45+"], size=N, p=[0.25, 0.35, 0.25, 0.15])
gizli = rng.normal(0, 1, N) + np.select([kanal == "Mobil", kanal == "Web"], [0.35, 0.10], -0.30)

def likert(yuk: float, esik_kayma: float) -> np.ndarray:
    surekli = yuk * gizli + rng.normal(0, 0.75, N) + esik_kayma
    return np.clip(np.round(3 + surekli), 1, 5).astype(int)

maddeler = {f"m{i}": likert(y, k) for i, (y, k) in enumerate(
    [(0.9, 0.3), (0.8, -0.1), (0.7, -0.3), (0.85, 0.0), (1.0, 0.2)], start=1)}
toplam = sum(maddeler.values())
tavsiye = np.where(toplam + rng.normal(0, 2.0, N) >= 16, "Evet", "Hayır")

df = pd.DataFrame({"katilimci": [f"K{i:03d}" for i in range(1, N + 1)],
                   "yas_grubu": yas_grubu, "kanal": kanal, **maddeler, "tavsiye": tavsiye})
df.to_csv("ornekler/bva121/anket_yanitlari.csv", index=False)
print(df.head(), "\n", df["tavsiye"].value_counts(), sep="")
