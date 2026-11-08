"""BVA106 · 5 milyon satırlık sentetik "tıklama ve satın alma olayı" verisi üretir.
# test: yavas

Çıktı: ornekler/bva106/veri_buyuk/olaylar/ay=YYYY-MM/parca.parquet  (aylara bölünmüş Parquet)
Boyut: ~5 milyon satır, diskte yaklaşık 60–80 MB. Depoya eklenmez (.gitignore); her bilgisayarda üretilir.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva106/buyuk_veri_uret.py            # 5 milyon satır
    python ornekler/bva106/buyuk_veri_uret.py 20000000   # 20 milyon satır (daha büyük deneme)
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5_000_000
KLASOR = Path("ornekler/bva106/veri_buyuk/olaylar")
rng = np.random.default_rng(106)

iller = np.array(["İstanbul", "Ankara", "İzmir", "Bursa", "Antalya", "Konya", "Adana", "Gaziantep",
                  "Kayseri", "Samsun", "Trabzon", "Eskişehir", "Diyarbakır", "Sinop", "Kastamonu",
                  "Erzurum", "Van", "Muğla"])
il_p = np.array([25, 10, 8, 5, 5, 4, 4, 3.5, 3, 4, 3, 2.5, 3, 6, 3, 2.5, 2, 2.5])
il_p = il_p / il_p.sum()
kategoriler = np.array(["Elektronik", "Gıda", "Ev & Yaşam", "Kitap & Kırtasiye", "Giyim", "Spor & Outdoor"])
ort_fiyat = np.array([1900, 260, 640, 160, 560, 680])

baslangic = np.datetime64("2025-01-01T00:00:00")
saniye = rng.integers(0, 365 * 24 * 3600, N)
zaman = baslangic + saniye.astype("timedelta64[s]")
olay_tipi = rng.choice(np.array(["goruntuleme", "sepete_ekle", "satin_alma"]), size=N, p=[0.80, 0.14, 0.06])
il_idx = rng.choice(len(iller), size=N, p=il_p)
kat_idx = rng.choice(len(kategoriler), size=N, p=[0.25, 0.2, 0.18, 0.1, 0.17, 0.1])
tutar = np.where(olay_tipi == "satin_alma",
                 np.round(ort_fiyat[kat_idx] * rng.lognormal(0, 0.45, N), 2), np.nan)

df = pd.DataFrame({
    "olay_zamani": zaman,
    "musteri_no": rng.integers(1, 250_001, N, dtype=np.int64),
    "il": iller[il_idx],
    "kategori": kategoriler[kat_idx],
    "olay_tipi": olay_tipi,
    "tutar_tl": tutar,
})
df["ay"] = df["olay_zamani"].dt.strftime("%Y-%m")
for ay, parca in df.groupby("ay"):
    hedef = KLASOR / f"ay={ay}"
    hedef.mkdir(parents=True, exist_ok=True)
    parca.drop(columns="ay").to_parquet(hedef / "parca.parquet", index=False)
print(f"{N:,} satır yazıldı -> {KLASOR}")
