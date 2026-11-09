"""Etik · Bir sınıflandırma modelinde grup adaletini ölçmek (demografik eşitlik ve fırsat eşitliği).

Senaryo: BVA104'teki müşteri kaybı modeli "kaybedilecek" dediği müşterilere indirim kuponu
gönderecek. Kupon bir fayda olduğu için iki soruyu sorarız:
  1) Kadın ve erkek müşterilere kupon verilme oranı (seçilme oranı) ne kadar farklı?
  2) Gerçekten kaybedilecek müşteriler arasında modelin yakalama oranı (duyarlılık) farklı mı?

Ayrıca cinsiyet sütununu modelden çıkarmanın ("görmezden gelerek adalet") farkı
kapatıp kapatmadığını kontrol ederiz. Bu sentetik veride cinsiyet diğer değişkenlerle
ilişkili değildir; gerçek verilerde vekil (proxy) değişkenler aynı bilgiyi taşıyabilir.

Çalıştırma (depo kökünden): python ornekler/etik/adalet_olcutleri.py
"""

# %% Kurulum
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

SAYISAL = ["yas", "kayit_suresi_gun", "siparis_sayisi", "toplam_harcama", "ort_sepet",
           "son_siparisten_gun", "iade_orani", "ort_kargo_gun", "mobil_orani"]

df = pd.read_csv("ornekler/veri/musteri_kayip.csv").merge(
    pd.read_csv("ornekler/bva104/egitim_test_bolumu.csv"), on="musteri_id")
df["premium"] = (df["uyelik"] == "Premium").astype(int)
df["kadin"] = (df["cinsiyet"] == "K").astype(int)
egitim, test = df[df["bolum"] == "egitim"], df[df["bolum"] == "test"].copy()


def grup_olcutleri(tablo: pd.DataFrame, tahmin_sutunu: str) -> pd.DataFrame:
    """Her cinsiyet için seçilme oranı, duyarlılık (TPR) ve yanlış alarm oranı (FPR)."""
    satirlar = []
    for cinsiyet, g in tablo.groupby("cinsiyet"):
        satirlar.append({
            "cinsiyet": cinsiyet,
            "n": len(g),
            "gercek_kayip_orani": g["kayip"].mean(),
            "secilme_orani": g[tahmin_sutunu].mean(),
            "duyarlilik_TPR": g.loc[g["kayip"] == 1, tahmin_sutunu].mean(),
            "yanlis_alarm_FPR": g.loc[g["kayip"] == 0, tahmin_sutunu].mean(),
        })
    return pd.DataFrame(satirlar).set_index("cinsiyet")


# %% İki model: cinsiyet özelliği dahil ve hariç
for ad, ozellikler in [("Cinsiyet dahil", SAYISAL + ["premium", "kadin"]),
                       ("Cinsiyet hariç", SAYISAL + ["premium"])]:
    model = make_pipeline(StandardScaler(), LogisticRegression(C=np.inf, max_iter=10000, tol=1e-10))
    model.fit(egitim[ozellikler], egitim["kayip"])
    test["tahmin"] = (model.predict_proba(test[ozellikler])[:, 1] >= 0.5).astype(int)

    o = grup_olcutleri(test, "tahmin")
    dp_fark = o.loc["K", "secilme_orani"] - o.loc["E", "secilme_orani"]
    eo_fark = o.loc["K", "duyarlilik_TPR"] - o.loc["E", "duyarlilik_TPR"]
    oran = o["secilme_orani"].min() / o["secilme_orani"].max()

    print(f"\n=== {ad} ===")
    print(o.round(3).to_string())
    print(f"Demografik eşitlik farkı (K - E seçilme oranı): {dp_fark:+.3f}")
    print(f"Fırsat eşitliği farkı   (K - E duyarlılık)    : {eo_fark:+.3f}")
    print(f"Seçilme oranları oranı (küçük / büyük)         : {oran:.2f}  (0,80 altı: 'beşte dört kuralı' uyarısı)")
