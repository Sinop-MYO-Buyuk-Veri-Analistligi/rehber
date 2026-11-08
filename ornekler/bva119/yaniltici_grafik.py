"""BVA119 · Aynı veriden "yanıltıcı" ve "dürüst" iki grafik üretir (Python + Matplotlib).

Veri: BVA107'de test ettiğimiz 2025 Mobil ve Web ortalama sepet tutarları.
İstatistiksel olarak anlamlı bir fark YOK (p = 0,137); ama kesik eksenli grafik
büyük bir fark varmış izlenimi verir.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva119/yaniltici_grafik.py
Çıktı: docs/assets/gorseller/bva119_yaniltici.png ve bva119_durust.png
"""

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("ornekler/bva107/siparis_tutarlari_2025.csv")
ozet = df.groupby("kanal")["tutar"].agg(["mean", "sem"])
kanallar, ort = ozet.index.tolist(), ozet["mean"].tolist()
hata = (1.96 * ozet["sem"]).tolist()  # yaklaşık %95 güven aralığı
renk = ["#5C6BC0", "#26A69A"]

# 1) Yanıltıcı: y ekseni 2.500'den başlıyor, başlık abartılı, belirsizlik yok
fig, ax = plt.subplots(figsize=(5, 4), dpi=110)
ax.bar(kanallar, ort, color=renk)
ax.set_ylim(2500, 2680)
ax.set_title("Web müşterisi ÇOK daha fazla harcıyor!", fontsize=12, fontweight="bold")
ax.set_ylabel("Ortalama sepet (TL)")
fig.tight_layout()
fig.savefig("docs/assets/gorseller/bva119_yaniltici.png")
plt.close(fig)

# 2) Dürüst: eksen 0'dan başlıyor, güven aralığı gösteriliyor, başlık ölçülü
fig, ax = plt.subplots(figsize=(5, 4), dpi=110)
ax.bar(kanallar, ort, color=renk, yerr=hata, capsize=8)
ax.set_ylim(0, 3200)
ax.set_title("Ortalama sepet tutarı (2025, %95 GA)\nFark istatistiksel olarak anlamlı değil (p = 0,14)", fontsize=10)
ax.set_ylabel("Ortalama sepet (TL)")
for x, y in zip(kanallar, ort):
    ax.text(x, y / 2, f"{y:,.0f} TL".replace(",", "."), ha="center", color="white", fontweight="bold")
fig.tight_layout()
fig.savefig("docs/assets/gorseller/bva119_durust.png")
plt.close(fig)
print("Grafikler docs/assets/gorseller/ klasörüne kaydedildi.")
