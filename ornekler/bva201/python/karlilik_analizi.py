"""BVA201 · Uçtan uca vaka: 2025 kârlılığı hangi kategori ve kanalda eriyor? (Python + pandas)

Varsayımlar (raporda açıkça yazılmalıdır):
  * Maliyet = adet x birim fiyat x ürünün maliyet oranı (indirim maliyeti düşürmez).
  * İade edilen siparişlerin cirosu tamamen geri ödenir; ürün stoğa döner (maliyet oluşmaz).

Çalıştırma (depo kök klasöründen):
    python ornekler/bva201/python/karlilik_analizi.py
"""

import pandas as pd

# %% 1) Veriyi birleştir: sipariş satırı + sipariş + ürün
kalem = pd.read_csv("ornekler/veri/siparis_kalemleri.csv")
siparis = pd.read_csv("ornekler/veri/siparisler.csv", parse_dates=["siparis_tarihi"])
urun = pd.read_csv("ornekler/veri/urunler.csv")
df = (kalem.merge(siparis, on="siparis_id")
          .merge(urun[["urun_id", "kategori", "birim_maliyet_orani"]], on="urun_id"))
df = df[df["siparis_tarihi"].dt.year == 2025]

# %% 2) Kalem bazında brüt ciro, indirim, iade ve maliyet
df["brut_ciro"] = df["adet"] * df["birim_fiyat"]
df["indirim_tl"] = df["brut_ciro"] - df["satir_tutari"]
df["net_ciro"] = df["satir_tutari"].where(df["iade"] == 0, 0.0)
df["maliyet"] = (df["brut_ciro"] * df["birim_maliyet_orani"]).where(df["iade"] == 0, 0.0)
df["brut_kar"] = df["net_ciro"] - df["maliyet"]

# %% 3) Kategori x kanal özeti
ozet = df.groupby(["kategori", "kanal"]).agg(
    net_ciro=("net_ciro", "sum"), brut_kar=("brut_kar", "sum"),
    indirim=("indirim_tl", "sum"), brut_ciro=("brut_ciro", "sum"))
ozet["marj_yuzde"] = 100 * ozet["brut_kar"] / ozet["net_ciro"]
ozet["indirim_payi_yuzde"] = 100 * ozet["indirim"] / ozet["brut_ciro"]
ozet["iade_orani_yuzde"] = df.groupby(["kategori", "kanal"])["iade"].mean() * 100  # iade edilen satır oranı

toplam_marj = 100 * df["brut_kar"].sum() / df["net_ciro"].sum()
print(f"2025 toplam: net ciro {df['net_ciro'].sum():,.0f} TL · brüt kâr {df['brut_kar'].sum():,.0f} TL "
      f"· marj %{toplam_marj:.1f}\n")
sutunlar = ["net_ciro", "brut_kar", "marj_yuzde", "indirim_payi_yuzde", "iade_orani_yuzde"]
print("Marjı en DÜŞÜK 5 kategori-kanal kombinasyonu:")
print(ozet.sort_values("marj_yuzde")[sutunlar].head(5).round(1).to_string())
print("\nKategori bazında marj (%):")
kat = df.groupby("kategori")[["brut_kar", "net_ciro"]].sum()
print((100 * kat["brut_kar"] / kat["net_ciro"]).sort_values().round(1).to_string())
