"""Kısa Yollar · Sık yapılan 10 işin pandas karşılığı ve SQL ile çapraz kontrolü.

Her işin pandas çözümü bu dosyada, SQL çözümü kisa_yollar.sql dosyasındadır.
Betik iki çözümü de çalıştırır ve sonuçların aynı olduğunu doğrular.

Çalıştırma (depo kökünden): python ornekler/kisa_yollar/kisa_yollar.py
"""

# %% Kurulum
import re
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd

VERI = "ornekler/veri/"
musteriler_ham = pd.read_csv(VERI + "musteriler_ham.csv")
musteriler = pd.read_csv(VERI + "musteriler.csv")
urunler = pd.read_csv(VERI + "urunler.csv")
siparisler = pd.read_csv(VERI + "siparisler.csv", parse_dates=["siparis_tarihi"])
kalemler = pd.read_csv(VERI + "siparis_kalemleri.csv")

# SQL dosyasını bölümlere ayır ve DuckDB'de görünümleri kur
SQL = Path("ornekler/kisa_yollar/kisa_yollar.sql").read_text(encoding="utf-8")
BOLUMLER = dict(re.findall(r"--8<-- \[start:(\w+)\]\n(.*?)\n-- --8<-- \[end:\1\]", SQL, re.S))
con = duckdb.connect()
con.execute(BOLUMLER["kurulum"])


def sql(ad: str) -> pd.DataFrame:
    return con.execute(BOLUMLER[ad]).fetchdf()


# %% 1) Eksik değer oranı
# --8<-- [start:g1]
eksik = musteriler_ham.isna().mean().round(4)
# --8<-- [end:g1]
print("1) Yaş sütununda eksik oranı:", eksik["yas"])
assert eksik["yas"] == sql("g1").iloc[0, 0]

# %% 2) Kopya kayıt sayısı
# --8<-- [start:g2]
kopya = musteriler_ham.duplicated(subset="musteri_id").sum()
# --8<-- [end:g2]
print("2) Kopya müşteri kaydı:", kopya)
assert kopya == sql("g2").iloc[0, 0]

# %% 3) Gruplu özet
# --8<-- [start:g3]
ozet = siparisler.groupby("kanal")["iade"].agg(siparis="size", iade_orani="mean").round(3)
# --8<-- [end:g3]
print("3) Kanal özeti:\n", ozet)
s3 = sql("g3").set_index("kanal")
assert (ozet["siparis"] == s3["siparis"]).all() and np.allclose(ozet["iade_orani"], s3["iade_orani"])

# %% 4) Yüzde dağılım
# --8<-- [start:g4]
pay = siparisler["odeme_yontemi"].value_counts(normalize=True).round(3)
# --8<-- [end:g4]
print("4) Ödeme yöntemi payları:\n", pay)
assert np.allclose(pay.sort_index(), sql("g4").set_index("odeme_yontemi")["pay"].sort_index())

# %% 5) Sol birleştirme (LEFT JOIN)
# --8<-- [start:g5]
birlesik = siparisler.merge(musteriler[["musteri_id", "sehir"]],
                            on="musteri_id", how="left", validate="m:1")
# --8<-- [end:g5]
print("5) Birleştirme sonrası satır:", len(birlesik), "· şehri boş kalan:", birlesik["sehir"].isna().sum())
s5 = sql("g5")
assert len(birlesik) == len(siparisler) == len(s5) and s5["sehir"].isna().sum() == birlesik["sehir"].isna().sum()

# %% 6) Aylık toplam
# --8<-- [start:g6]
aylik = siparisler.groupby(siparisler["siparis_tarihi"].dt.to_period("M")).size()
# --8<-- [end:g6]
print("6) İlk üç ay:", aylik.head(3).to_dict())
assert (aylik.to_numpy() == sql("g6")["siparis"].to_numpy()).all()

# %% 7) Grup içinde ilk 3
# --8<-- [start:g7]
adet = (kalemler.merge(urunler, on="urun_id")
        .groupby(["kategori", "urun_adi"], as_index=False)["adet"].sum())
ilk3 = adet.sort_values("adet", ascending=False).groupby("kategori").head(3)
# --8<-- [end:g7]
print("7) Her kategorinin en çok satan 3 ürünü:", len(ilk3), "satır")
s7 = sql("g7")
for kategori, grup in ilk3.groupby("kategori"):
    assert sorted(grup["adet"]) == sorted(s7.loc[s7["kategori"] == kategori, "adet"])

# %% 8) Koşullu sütun
# --8<-- [start:g8]
siparisler["teslimat"] = np.where(siparisler["kargo_suresi_gun"] > 3, "Geç", "Zamanında")
# --8<-- [end:g8]
teslimat = siparisler["teslimat"].value_counts().sort_index()
print("8) Teslimat:", teslimat.to_dict())
assert teslimat.to_dict() == sql("g8").set_index("teslimat")["siparis"].to_dict()

# %% 9) Bir önceki döneme göre yüzde değişim
# --8<-- [start:g9]
degisim = aylik.pct_change().round(3)
# --8<-- [end:g9]
print("9) İlk üç ayın değişimi:", degisim.head(3).to_dict())
assert np.allclose(degisim.iloc[1:].to_numpy(), sql("g9")["degisim"].iloc[1:].to_numpy())

# %% 10) Aykırı değer (IQR kuralı)
# --8<-- [start:g10]
tutar = kalemler.groupby("siparis_id")["satir_tutari"].sum()
q1, q3 = tutar.quantile([0.25, 0.75])
aykiri = (tutar > q3 + 1.5 * (q3 - q1)).sum()
# --8<-- [end:g10]
print(f"10) Q1 = {q1:.2f}, Q3 = {q3:.2f}, üst sınır = {q3 + 1.5 * (q3 - q1):.2f}, aykırı sipariş = {aykiri}")
assert aykiri == sql("g10").iloc[0, 0]

print("\nTüm kısa yollar pandas ve SQL'de aynı sonucu verdi.")
