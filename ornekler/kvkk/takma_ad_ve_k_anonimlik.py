"""KVKK · Veri paylaşmadan önce takma ad (pseudonymization) ve k-anonimlik kontrolü.

Senaryo: Pazarlama ajansı müşteri bölütleme için müşteri tablosunu istiyor.
Tabloyu paylaşmadan önce:
  1) Doğrudan tanımlayıcıyı (müşteri no) anahtarlı özetle (HMAC) takma ada çeviririz.
  2) Dolaylı tanımlayıcıları (yaş, kayıt tarihi, şehir) genelleştiririz.
  3) k-anonimliği ölçeriz: her (bölge, yaş grubu, cinsiyet) birleşiminde en az k kişi olmalı.

Not: Takma adlı veri KVKK açısından hâlâ KİŞİSEL VERİDİR (anahtarı bilen kişiyi bulabilir).
Gerçek anonimleştirme için kişinin hiçbir şekilde belirlenememesi gerekir.

Çalıştırma (depo kökünden): python ornekler/kvkk/takma_ad_ve_k_anonimlik.py
"""

# %% Kurulum
import hashlib
import hmac
import os

import pandas as pd

# Gerçek projede anahtar koda yazılmaz; ortam değişkeninden veya kasadan (vault) okunur.
GIZLI_ANAHTAR = os.environ.get("BVA_GIZLI_ANAHTAR", "yalnizca-ornek-anahtar").encode("utf-8")
K = 5  # Her grupta en az kaç kişi olmalı?


def takma_ad(deger: str) -> str:
    """Aynı girdiye her zaman aynı, anahtarı bilmeyenin geri çeviremeyeceği bir kod üretir."""
    return hmac.new(GIZLI_ANAHTAR, deger.encode("utf-8"), hashlib.sha256).hexdigest()[:12]


def k_anonimlik(tablo: pd.DataFrame, sutunlar: list[str]) -> tuple[int, int]:
    """En küçük grup büyüklüğünü (k) ve K'nin altında kalan kişi sayısını döndürür."""
    gruplar = tablo.groupby(sutunlar, observed=True).size()
    return int(gruplar.min()), int(gruplar[gruplar < K].sum())


musteriler = pd.read_csv("ornekler/veri/musteriler.csv")
iller = pd.read_csv("ornekler/veri/iller.csv")

# %% 1) Doğrudan tanımlayıcı -> takma ad
paylasim = musteriler.copy()
paylasim.insert(0, "musteri_kodu", paylasim["musteri_id"].map(takma_ad))
paylasim = paylasim.drop(columns=["musteri_id"])

# %% 2) Önce yalnızca yaşı gruplayalım ve riski ölçelim
paylasim["yas_grubu"] = pd.cut(
    paylasim["yas"],
    bins=[17, 24, 34, 44, 54, 120],
    labels=["18-24", "25-34", "35-44", "45-54", "55+"],
)
paylasim["kayit_yili"] = paylasim["kayit_tarihi"].str[:4]
paylasim = paylasim.drop(columns=["yas", "kayit_tarihi"])

k1, riskli1 = k_anonimlik(paylasim, ["sehir", "yas_grubu", "cinsiyet"])
print(f"Şehir + yaş grubu + cinsiyet : k = {k1:>3}, {K}'ten küçük gruplardaki kişi = {riskli1}")

# %% 3) Şehri bölgeye genelleştirelim ve tekrar ölçelim
paylasim = paylasim.merge(iller[["il", "bolge"]], left_on="sehir", right_on="il", how="left")
paylasim = paylasim.drop(columns=["sehir", "il"])

k2, riskli2 = k_anonimlik(paylasim, ["bolge", "yas_grubu", "cinsiyet"])
print(f"Bölge + yaş grubu + cinsiyet : k = {k2:>3}, {K}'ten küçük gruplardaki kişi = {riskli2}")

# %% 4) Hâlâ küçük kalan grupları bastıralım (paylaşımdan çıkaralım)
boyut = paylasim.groupby(["bolge", "yas_grubu", "cinsiyet"], observed=True)["musteri_kodu"].transform("size")
paylasim_son = paylasim[boyut >= K]
k3, _ = k_anonimlik(paylasim_son, ["bolge", "yas_grubu", "cinsiyet"])
print(f"Bastırmadan sonra           : k = {k3:>3}, paylaşılan kayıt = {len(paylasim_son)} / {len(musteriler)}")

print()
print(paylasim_son.head(3).to_string(index=False))

assert k3 >= K
