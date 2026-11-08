"""BVA108 · Aylık ciro tahmini: Holt-Winters üstel düzeltme (Python + statsmodels).

Model: toplamsal hata, toplamsal eğilim, toplamsal mevsimsellik (ETS AAA), periyot = 12 ay.
Eğitim: 2024-01 … 2025-12 (24 ay) · Sınama: 2026-01 … 2026-03 gerçekleşen değerler.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva108/python/satis_tahmini.py
"""

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

# %% 1) Veriyi zaman serisine çevir
gecmis = pd.read_csv("ornekler/veri/aylik_satis.csv")
gercek = pd.read_csv("ornekler/veri/aylik_satis_2026_ilk_ceyrek.csv")
seri = pd.Series(gecmis["ciro_tl"].values, index=pd.period_range("2024-01", periods=len(gecmis), freq="M"))

# %% 2) Modeli kur ve parametreleri (alfa, beta, gama) veriden tahmin et
model = ExponentialSmoothing(seri, trend="add", seasonal="add", seasonal_periods=12).fit()
print("Düzeltme parametreleri:", {k: round(v, 3) for k, v in model.params.items()
                                  if k in ("smoothing_level", "smoothing_trend", "smoothing_seasonal")})

# %% 3) Üç ay ileri tahmin ve gerçekleşenle karşılaştırma
tahmin = model.forecast(3)
sonuc = pd.DataFrame({"ay": gercek["ay"], "tahmin_tl": tahmin.values.round(0), "gercek_tl": gercek["ciro_tl"]})
sonuc["hata_yuzde"] = (100 * (sonuc["tahmin_tl"] - sonuc["gercek_tl"]) / sonuc["gercek_tl"]).round(1)
print(sonuc.to_string(index=False))
mape = np.mean(np.abs(sonuc["hata_yuzde"]))
print(f"MAPE (ortalama mutlak yüzde hata): %{mape:.1f}")

# %% 4) Naif kıyas modeli: "geçen yılın aynı ayı x yıllık büyüme"
naif = gecmis["ciro_tl"].iloc[12:15].values * (gecmis["ciro_tl"].iloc[12:].sum() / gecmis["ciro_tl"].iloc[:12].sum())
naif_mape = np.mean(np.abs(100 * (naif - gercek["ciro_tl"]) / gercek["ciro_tl"]))
print(f"Naif mevsimsel model MAPE: %{naif_mape:.1f}")
