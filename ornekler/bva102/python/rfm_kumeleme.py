"""BVA102 · RFM analizi ve k-ortalamalar ile müşteri segmentasyonu (Python + scikit-learn).

RFM: Recency (son alışverişten bu yana geçen gün), Frequency (sipariş sayısı),
Monetary (toplam harcama). Analiz tarihi: 2025-12-31.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva102/python/rfm_kumeleme.py
"""

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

ANALIZ_TARIHI = pd.Timestamp("2025-12-31")
K = 4

# %% 1) RFM tablosunu oluştur
siparisler = pd.read_csv("ornekler/veri/siparisler.csv", parse_dates=["siparis_tarihi"])
kalemler = pd.read_csv("ornekler/veri/siparis_kalemleri.csv")
tutar = kalemler.groupby("siparis_id", as_index=False)["satir_tutari"].sum()
df = siparisler.merge(tutar, on="siparis_id")
rfm = df.groupby("musteri_id").agg(
    recency=("siparis_tarihi", lambda s: (ANALIZ_TARIHI - s.max()).days),
    frequency=("siparis_id", "count"),
    monetary=("satir_tutari", "sum"),
).sort_index()

# %% 2) Ön işleme: çarpık dağılımlar için log(1+x), ardından standartlaştırma (z-puanı)
X = np.log1p(rfm[["recency", "frequency", "monetary"]])
X = StandardScaler().fit_transform(X)

# %% 3) k-ortalamalar. Başlangıç merkezleri yüzdeliklerden seçildi; böylece R ile aynı sonuç alınır
baslangic = np.quantile(X, [0.125, 0.375, 0.625, 0.875], axis=0)
model = KMeans(n_clusters=K, init=baslangic, n_init=1, algorithm="lloyd", max_iter=300)
rfm["kume"] = model.fit_predict(X)

# %% 4) Kümeleri profille ve iş diline çevir
profil = rfm.groupby("kume").agg(musteri=("recency", "size"), recency=("recency", "median"),
                                  frequency=("frequency", "median"), monetary=("monetary", "median"))
profil = profil.sort_values("monetary", ascending=False)
print(profil.round(1))
print(f"\nToplam müşteri: {len(rfm)} · Toplam içi kareler toplamı (inertia): {model.inertia_:.1f}")
