"""BVA107 · Mobil ve Web siparişlerinin sepet tutarı farklı mı? (Python + SciPy)

Adımlar: veri hazırlama -> betimsel istatistik -> %95 güven aralığı ->
Welch t-testi -> etki büyüklüğü -> parametrik olmayan kontrol (Mann-Whitney U).

Çalıştırma (depo kök klasöründen):
    python ornekler/bva107/python/kanal_sepet_testi.py
Bu betik ayrıca Excel ve SPSS örneklerinin kullandığı
ornekler/bva107/siparis_tutarlari_2025.csv dosyasını üretir.
"""

import numpy as np
import pandas as pd
from scipy import stats

# %% 1) Veriyi hazırla: 2025 yılı Mobil ve Web siparişlerinin toplam tutarı
kalemler = pd.read_csv("ornekler/veri/siparis_kalemleri.csv")
siparisler = pd.read_csv("ornekler/veri/siparisler.csv", parse_dates=["siparis_tarihi"])
tutar = kalemler.groupby("siparis_id", as_index=False)["satir_tutari"].sum()
df = siparisler.merge(tutar, on="siparis_id")
df = df[(df["siparis_tarihi"].dt.year == 2025) & (df["kanal"].isin(["Mobil", "Web"]))]
df = df[["siparis_id", "kanal", "satir_tutari"]].rename(columns={"satir_tutari": "tutar"})
df["tutar"] = df["tutar"].round(2)
df.to_csv("ornekler/bva107/siparis_tutarlari_2025.csv", index=False)

# %% 2) Betimsel istatistik
ozet = df.groupby("kanal")["tutar"].agg(n="count", ortalama="mean", ortanca="median", std="std")
print(ozet.round(2), "\n")

# %% 3) Her kanal için ortalamanın %95 güven aralığı (t dağılımı)
for kanal, grup in df.groupby("kanal")["tutar"]:
    n, ort, ss = len(grup), grup.mean(), grup.std(ddof=1)
    hata = stats.t.ppf(0.975, df=n - 1) * ss / np.sqrt(n)
    print(f"{kanal:<6} ortalama {ort:8.2f} TL, %95 GA: [{ort - hata:8.2f} ; {ort + hata:8.2f}]")

# %% 4) Hipotez testi: H0 = iki kanalın ortalama sepet tutarı eşittir
mobil = df.loc[df["kanal"] == "Mobil", "tutar"]
web = df.loc[df["kanal"] == "Web", "tutar"]
t, p = stats.ttest_ind(mobil, web, equal_var=False)          # Welch t-testi
ortak_ss = np.sqrt((mobil.var(ddof=1) + web.var(ddof=1)) / 2)
cohen_d = (mobil.mean() - web.mean()) / ortak_ss               # etki büyüklüğü
u, p_u = stats.mannwhitneyu(mobil, web, alternative="two-sided")

print(f"\nWelch t = {t:.3f}, p = {p:.4f}, Cohen d = {cohen_d:.3f}")
print(f"Mann-Whitney U = {u:.0f}, p = {p_u:.4f}")
karar = "reddedilir" if p < 0.05 else "reddedilemez"
print(f"Sonuç (α = 0,05): H0 {karar}.")
