"""BVA104 · Müşteri kaybı (churn) tahmini: lojistik regresyon + karar ağacı (Python + scikit-learn).

Çalıştırma (depo kök klasöründen):
    python ornekler/bva104/python/kayip_tahmini.py
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

SAYISAL = ["yas", "kayit_suresi_gun", "siparis_sayisi", "toplam_harcama", "ort_sepet",
           "son_siparisten_gun", "iade_orani", "ort_kargo_gun", "mobil_orani"]

# %% 1) Veri ve sabit eğitim/test bölümü
df = pd.read_csv("ornekler/veri/musteri_kayip.csv").merge(
    pd.read_csv("ornekler/bva104/egitim_test_bolumu.csv"), on="musteri_id")
df["premium"] = (df["uyelik"] == "Premium").astype(int)
df["kadin"] = (df["cinsiyet"] == "K").astype(int)
OZELLIKLER = SAYISAL + ["premium", "kadin"]
egitim, test = df[df["bolum"] == "egitim"], df[df["bolum"] == "test"]
X_e, y_e, X_t, y_t = egitim[OZELLIKLER], egitim["kayip"], test[OZELLIKLER], test["kayip"]
print(f"Eğitim: {len(egitim)} · Test: {len(test)} · Test kümesinde kayıp oranı: {y_t.mean():.1%}")

# %% 2) Modeller: cezasız lojistik regresyon (R'daki glm ile aynı) ve sığ bir karar ağacı
modeller = {
    # C = sonsuz -> ceza (düzenlileştirme) yok; tol küçük tutularak R'daki glm ile aynı çözüme yakınsar
    "Lojistik regresyon": make_pipeline(StandardScaler(), LogisticRegression(C=np.inf, max_iter=10000, tol=1e-10)),
    "Karar ağacı (derinlik 4)": DecisionTreeClassifier(max_depth=4, min_samples_leaf=20, random_state=42),
}

# %% 3) Eğit, test kümesinde değerlendir
for ad, model in modeller.items():
    model.fit(X_e, y_e)
    olasilik = model.predict_proba(X_t)[:, 1]
    tahmin = (olasilik >= 0.5).astype(int)
    print(f"\n{ad}")
    print(f"  Doğruluk  : {accuracy_score(y_t, tahmin):.3f}")
    print(f"  Kesinlik  : {precision_score(y_t, tahmin):.3f}")
    print(f"  Duyarlılık: {recall_score(y_t, tahmin):.3f}")
    print(f"  F1        : {f1_score(y_t, tahmin):.3f}")
    print(f"  ROC AUC   : {roc_auc_score(y_t, olasilik):.3f}")
    print("  Karışıklık matrisi [[DN, YP], [YN, DP]]:", confusion_matrix(y_t, tahmin).tolist())

# %% 4) Hangi değişken önemli? (karar ağacı önem puanları)
agac = modeller["Karar ağacı (derinlik 4)"]
onem = pd.Series(agac.feature_importances_, index=OZELLIKLER).sort_values(ascending=False)
print("\nKarar ağacına göre en önemli 3 değişken:", onem.head(3).round(3).to_dict())
