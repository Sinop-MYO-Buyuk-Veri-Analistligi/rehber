"""BVA209 · Satış panosu: KPI kartları + 3 grafik (Python: Matplotlib statik, Plotly etkileşimli).

Çalıştırma (depo kök klasöründen):
    python ornekler/bva209/python/satis_panosu.py
Çıktılar: docs/assets/gorseller/bva209_pano.png  ve  docs/assets/gorseller/bva209_pano.html
"""

import matplotlib.pyplot as plt
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# %% 1) Veri modeli: olgu tablosu (sipariş kalemi) + boyutlar
k = pd.read_csv("ornekler/veri/siparis_kalemleri.csv")
s = pd.read_csv("ornekler/veri/siparisler.csv", parse_dates=["siparis_tarihi"])
m = pd.read_csv("ornekler/veri/musteriler.csv")
u = pd.read_csv("ornekler/veri/urunler.csv")
df = k.merge(s, on="siparis_id").merge(m[["musteri_id", "sehir"]], on="musteri_id").merge(
    u[["urun_id", "kategori"]], on="urun_id")
y25 = df[df["siparis_tarihi"].dt.year == 2025]
s25 = s[s["siparis_tarihi"].dt.year == 2025]

# %% 2) KPI'lar (2025) — Power BI DAX ve Tableau hesaplanmış alanlarıyla aynı tanımlar
net_ciro = y25["satir_tutari"].sum()   # indirim sonrası, iade öncesi
siparis_sayisi = s25["siparis_id"].nunique()
ort_sepet = net_ciro / siparis_sayisi
iade_orani = s25["iade"].mean()
ciro_2024 = df.loc[df["siparis_tarihi"].dt.year == 2024, "satir_tutari"].sum()
buyume = net_ciro / ciro_2024 - 1
# Ciro = indirim sonrası satış tutarı (iadeler düşülmemiş). Sayılar Türkçe biçimde: 16,27 · 6.378
kpi = {"Ciro (2025)": f"{net_ciro / 1e6:.2f} M TL".replace(".", ","),
       "Sipariş": f"{siparis_sayisi:,}".replace(",", "."),
       "Ortalama sepet": f"{ort_sepet:,.0f} TL".replace(",", "."),
       "İade oranı": f"%{100 * iade_orani:.1f}".replace(".", ","),
       "Yıllık büyüme": f"%{100 * buyume:.1f}".replace(".", ",")}
for ad, deger in kpi.items():
    print(f"{ad:<16}: {deger}")

aylik = df.groupby(df["siparis_tarihi"].dt.to_period("M"))["satir_tutari"].sum() / 1e6
kategori = y25.groupby("kategori")["satir_tutari"].sum().sort_values() / 1e6
il = y25.groupby("sehir")["satir_tutari"].sum().nlargest(8).sort_values() / 1e6

# %% 3) Statik pano (Matplotlib) — raporlara eklemek için
fig = plt.figure(figsize=(12, 7), dpi=100)
fig.suptitle("Karadeniz Ticaret · Satış Panosu (2025)", fontsize=15, fontweight="bold", x=0.02, ha="left")
for i, (ad, deger) in enumerate(kpi.items()):
    ax = fig.add_axes([0.02 + i * 0.196, 0.80, 0.18, 0.1])
    ax.axis("off")
    ax.text(0, 0.65, ad, fontsize=10, color="#555")
    ax.text(0, 0.05, deger, fontsize=17, fontweight="bold", color="#283593")
ax1 = fig.add_axes([0.05, 0.08, 0.42, 0.62])
ax1.plot(aylik.index.to_timestamp(), aylik.values, marker="o", color="#3949AB")
ax1.set_title("Aylık ciro (milyon TL, 2024–2025)", loc="left")
ax1.grid(alpha=0.3)
ax1.set_ylim(0)
ax2 = fig.add_axes([0.58, 0.44, 0.38, 0.26])
ax2.barh(kategori.index, kategori.values, color="#26A69A")
ax2.set_title("Kategoriye göre ciro (milyon TL)", loc="left")
ax3 = fig.add_axes([0.58, 0.08, 0.38, 0.26])
ax3.barh(il.index, il.values, color="#7E57C2")
ax3.set_title("Ciroda ilk 8 il (milyon TL)", loc="left")
for ax in (ax1, ax2, ax3):
    ax.spines[["top", "right"]].set_visible(False)
fig.savefig("docs/assets/gorseller/bva209_pano.png")

# %% 4) Etkileşimli pano (Plotly) — tarayıcıda yakınlaştırma ve üzerine gelince değer gösterme
p = make_subplots(rows=2, cols=2, specs=[[{"rowspan": 2}, {}], [None, {}]],
                  subplot_titles=("Aylık ciro (M TL)", "Kategoriye göre ciro (M TL)", "Ciroda ilk 8 il (M TL)"))
p.add_trace(go.Scatter(x=aylik.index.astype(str), y=aylik.values.round(2), mode="lines+markers", name="Ciro"), 1, 1)
p.add_trace(go.Bar(x=kategori.values.round(2), y=kategori.index, orientation="h", name="Kategori"), 1, 2)
p.add_trace(go.Bar(x=il.values.round(2), y=il.index, orientation="h", name="İl"), 2, 2)
p.update_layout(title="Karadeniz Ticaret · Satış Panosu (2025) — " + " · ".join(f"{a}: {d}" for a, d in kpi.items()),
                showlegend=False, height=560, template="plotly_white", title_font_size=13)
p.write_html("docs/assets/gorseller/bva209_pano.html", include_plotlyjs="cdn")
