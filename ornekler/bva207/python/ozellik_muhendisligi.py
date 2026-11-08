"""BVA207 · Özellik mühendisliği: ham işlemlerden müşteri özellikleri üret ve modele katkısını ölç.

1) pandas ile RFM + 7 davranış özelliği üretilir (analiz tarihi 2025-12-31; sonrası kullanılmaz -> sızıntı yok).
2) Aynı özellikler SQL ile (ozellikler.sql) üretilip pandas sonucuyla karşılaştırılır.
3) Kayıp modeli üç aşamada kurulur: yalnızca ham müşteri bilgileri -> + RFM -> + davranış özellikleri.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva207/python/ozellik_muhendisligi.py
"""

import duckdb
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

SON90 = pd.Timestamp("2025-10-02")       # son 90 gün: 2025-10-03 .. 2025-12-31
ONCEKI90 = pd.Timestamp("2025-07-04")    # önceki 90 gün: 2025-07-05 .. 2025-10-02

# %% 1) Sipariş düzeyine indir
s = pd.read_csv("ornekler/veri/siparisler.csv", parse_dates=["siparis_tarihi"])
k = pd.read_csv("ornekler/veri/siparis_kalemleri.csv")
u = pd.read_csv("ornekler/veri/urunler.csv")
sip = (k.groupby("siparis_id").agg(tutar=("satir_tutari", "sum"), indirim=("indirim_orani", "mean"))
        .reset_index().merge(s, on="siparis_id"))
sip = sip[sip["siparis_tarihi"] <= "2025-12-31"]

# %% 2) Müşteri düzeyinde yeni özellikler
def musteri_ozellikleri(g: pd.DataFrame) -> pd.Series:
    son = g["siparis_tarihi"] > SON90
    onceki = (g["siparis_tarihi"] > ONCEKI90) & ~son
    n = len(g)
    aralik = (g["siparis_tarihi"].max() - g["siparis_tarihi"].min()).days / (n - 1) if n > 1 else 365
    return pd.Series({
        "recency": (pd.Timestamp("2025-12-31") - g["siparis_tarihi"].max()).days,
        "frequency": n,
        "monetary": round(g["tutar"].sum(), 2),
        "siparis_son90": int(son.sum()),
        "harcama_son90": round(g.loc[son, "tutar"].sum(), 2),
        "siparis_egilimi": round((son.sum() + 1) / (onceki.sum() + 1), 3),   # >1: hızlanıyor
        "ort_indirim": round(g["indirim"].mean(), 4),
        "kasim_payi": round((g["siparis_tarihi"].dt.month == 11).mean(), 3),  # kampanya bağımlılığı
        "ort_siparis_araligi": round(aralik, 1),
    })

yeni = sip.groupby("musteri_id").apply(musteri_ozellikleri, include_groups=False)
cesit = (k.merge(s[["siparis_id", "musteri_id"]], on="siparis_id").merge(u[["urun_id", "kategori"]], on="urun_id")
          .groupby("musteri_id")["kategori"].nunique().rename("kategori_cesitliligi"))
yeni = yeni.join(cesit).reset_index()

# %% 3) Aynı özellikleri SQL ile üret ve karşılaştır
duckdb.sql(open("ornekler/bva207/sql/ozellikler.sql", encoding="utf-8").read())
sql = pd.read_csv("ornekler/bva207/ozellikler_sql.csv")
ortak = yeni.merge(sql, on="musteri_id", suffixes=("_py", "_sql"))
for c in ["recency", "frequency", "monetary", "siparis_son90", "harcama_son90", "siparis_egilimi",
          "kategori_cesitliligi", "ort_indirim", "kasim_payi", "ort_siparis_araligi"]:
    fark = (ortak[f"{c}_py"] - ortak[f"{c}_sql"]).abs().max()
    # Not: pandas "yarıyı çifte" yuvarlar (round half to even), SQL "yarıyı yukarı" yuvarlar;
    # bu yüzden yuvarlanmış sütunlarda son basamakta en fazla 1 birim fark görülebilir.
    assert fark <= 0.1 + 1e-9, (c, fark)
print(f"pandas ve SQL özellikleri {len(ortak)} müşteri için eşleşti (yalnızca yuvarlama farkı olabilir).")

# %% 4) Modele katkı: BVA104'teki aynı eğitim/test bölümü ve aynı kayıp etiketiyle
df = (pd.read_csv("ornekler/veri/musteri_kayip.csv")[["musteri_id", "yas", "cinsiyet", "uyelik",
                                                      "kayit_suresi_gun", "kayip"]]
        .merge(pd.read_csv("ornekler/bva104/egitim_test_bolumu.csv"), on="musteri_id")
        .merge(yeni, on="musteri_id"))
df["premium"] = (df["uyelik"] == "Premium").astype(int)
df["kadin"] = (df["cinsiyet"] == "K").astype(int)
df["log_monetary"] = np.log1p(df["monetary"])                 # çarpık değişkene log dönüşümü
HAM = ["yas", "kadin", "premium", "kayit_suresi_gun"]          # müşteri tablosundaki ham bilgiler
RFM = ["recency", "frequency", "log_monetary"]
DAVRANIS = ["siparis_son90", "harcama_son90", "siparis_egilimi", "kategori_cesitliligi",
            "ort_indirim", "kasim_payi", "ort_siparis_araligi"]
egitim, test = df[df["bolum"] == "egitim"], df[df["bolum"] == "test"]
for ad, ozellik in [("A) Yalnızca ham müşteri bilgisi (4)", HAM),
                    ("B) + RFM özellikleri (7)", HAM + RFM),
                    ("C) + davranış özellikleri (14)", HAM + RFM + DAVRANIS)]:
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000))
    model.fit(egitim[ozellik], egitim["kayip"])
    auc = roc_auc_score(test["kayip"], model.predict_proba(test[ozellik])[:, 1])
    print(f"{ad:<38} test ROC AUC = {auc:.3f}")
