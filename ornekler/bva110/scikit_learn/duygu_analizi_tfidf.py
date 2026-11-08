"""BVA110 · Türkçe ürün yorumlarında duygu analizi: TF-IDF + lojistik regresyon (scikit-learn).

Türkçe eklemeli bir dildir ("beğendim, beğenmedim, beğenmedik"). Bu yüzden kelime
n-gramlarına ek olarak karakter n-gramları kullanılır; aynı kökün farklı ekli
hâlleri ortak parçalar sayesinde yakalanır.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva110/scikit_learn/duygu_analizi_tfidf.py
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import FeatureUnion, make_pipeline

# %% 1) Veri ve katmanlı eğitim/test ayrımı (test kümesi diğer iki yöntemle de kullanılır)
df = pd.read_csv("ornekler/veri/yorumlar.csv")
egitim, test = train_test_split(df, test_size=0.2, stratify=df["duygu"], random_state=42)
test[["yorum_id", "yorum", "duygu"]].to_csv("ornekler/bva110/test_yorumlari.csv", index=False)
print(f"Eğitim: {len(egitim)} · Test: {len(test)}")

# %% 2) Metni sayılara çevir (TF-IDF) ve sınıflandırıcıyı eğit
ozellik = FeatureUnion([
    ("kelime", TfidfVectorizer(lowercase=True, ngram_range=(1, 2), min_df=2)),
    ("karakter", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2)),
])
model = make_pipeline(ozellik, LogisticRegression(max_iter=2000, class_weight="balanced"))
model.fit(egitim["yorum"], egitim["duygu"])

# %% 3) Değerlendirme
tahmin = model.predict(test["yorum"])
print(classification_report(test["duygu"], tahmin, digits=3))
etiketler = ["olumlu", "nötr", "olumsuz"]
print("Karışıklık matrisi (satır = gerçek, sütun = tahmin):", etiketler)
print(confusion_matrix(test["duygu"], tahmin, labels=etiketler))

# %% 4) Model hangi kelimelere bakıyor? (olumsuz sınıf için en ağır kelime özellikleri)
kelime_vek = model.named_steps["featureunion"].transformer_list[0][1]
n_kelime = len(kelime_vek.get_feature_names_out())
sinif = list(model.classes_).index("olumsuz")
agirlik = model.named_steps["logisticregression"].coef_[sinif][:n_kelime]
tum = pd.Series(agirlik, index=kelime_vek.get_feature_names_out())
en_guclu = tum[~tum.index.str.contains(" ")].nlargest(8)   # yalnızca tek kelimeler
print("\n'olumsuz' sınıfını en çok işaret eden kelimeler:", ", ".join(en_guclu.index))

# %% 5) Yeni yorumlar
ornekler = ["Kargo çok hızlıydı, ürün harika!", "Ürün bozuk geldi, param çöpe gitti.", "Fena değil, idare eder."]
for metin, etiket in zip(ornekler, model.predict(ornekler)):
    print(f"  {etiket:<8} <- {metin}")
