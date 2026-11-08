"""BVA103 · Veri temizleme ve keşifsel analiz (Python + pandas).

Soru: Temizlenmiş müşteri verisine göre hangi yaş grubu ve hangi bölge
müşteri başına daha çok harcıyor?

Çalıştırma (depo kök klasöründen):
    python ornekler/bva103/python/veri_temizleme_ve_kesif.py
"""

import unicodedata

import pandas as pd

VERI = "ornekler/veri/"


def anahtar(metin: str) -> str:
    """Türkçe harf ve büyük-küçük harf farklarını yok sayan karşılaştırma anahtarı.

    'İSTANBUL', ' istanbul ', 'Istanbul' -> 'istanbul'
    """
    metin = unicodedata.normalize("NFKD", str(metin).strip())
    metin = "".join(h for h in metin if not unicodedata.combining(h))
    return metin.replace("ı", "i").lower()


# %% 1) Ham veriyi oku ve tanı koy
ham = pd.read_csv(VERI + "musteriler_ham.csv")
print("Ham veri:", ham.shape[0], "satır")
print("Eksik değerler:\n", ham.isna().sum()[lambda s: s > 0], sep="")

# %% 2) Temizlik adımları
rapor = {}
df = ham.drop_duplicates().copy()
rapor["kopya satır silindi"] = len(ham) - len(df)

iller = pd.read_csv(VERI + "iller.csv")
il_sozlugu = {anahtar(il): il for il in iller["il"]}
duzeltilmis = df["sehir"].map(lambda s: il_sozlugu.get(anahtar(s)))
rapor["il adı düzeltildi"] = int((duzeltilmis != df["sehir"]).sum())
df["sehir"] = duzeltilmis

df["yas"] = pd.to_numeric(df["yas"], errors="coerce")
gecersiz = ~df["yas"].between(18, 100)
rapor["geçersiz/eksik yaş"] = int(gecersiz.sum())
df.loc[gecersiz, "yas"] = pd.NA

tarih = pd.to_datetime(df["kayit_tarihi"], format="%Y-%m-%d", errors="coerce")
tarih = tarih.fillna(pd.to_datetime(df["kayit_tarihi"], format="%d.%m.%Y", errors="coerce"))
rapor["tarih biçimi düzeltildi"] = int(df["kayit_tarihi"].str.contains(r"\.").sum())
df["kayit_tarihi"] = tarih

for adim, sayi in rapor.items():
    print(f"  - {adim}: {sayi}")

# %% 3) Siparişlerle birleştir ve müşteri başına harcamayı hesapla
kalemler = pd.read_csv(VERI + "siparis_kalemleri.csv")
siparisler = pd.read_csv(VERI + "siparisler.csv")
harcama = (kalemler.merge(siparisler[["siparis_id", "musteri_id"]], on="siparis_id")
           .groupby("musteri_id", as_index=False)["satir_tutari"].sum()
           .rename(columns={"satir_tutari": "toplam_harcama"}))
df = df.merge(harcama, on="musteri_id", how="left").fillna({"toplam_harcama": 0})
df = df.merge(iller[["il", "bolge"]], left_on="sehir", right_on="il", how="left")

# %% 4) Keşifsel analiz: yaş grubu ve bölge özetleri
df["yas_grubu"] = pd.cut(df["yas"], bins=[17, 24, 34, 44, 54, 100],
                         labels=["18-24", "25-34", "35-44", "45-54", "55+"])
ozet_yas = (df.groupby("yas_grubu", observed=True)["toplam_harcama"]
            .agg(musteri="count", ortalama_harcama="mean").round(0))
ozet_bolge = (df.groupby("bolge")["toplam_harcama"]
              .agg(musteri="count", ortalama_harcama="mean").round(0)
              .sort_values("ortalama_harcama", ascending=False))
print("\nYaş grubuna göre müşteri başına harcama (TL):\n", ozet_yas, sep="")
print("\nBölgeye göre müşteri başına harcama (TL):\n", ozet_bolge, sep="")
