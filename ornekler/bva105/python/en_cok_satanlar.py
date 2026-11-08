"""BVA105 · En çok satan K ürün: karma tablo (hash map) + yığın (heap) — Python.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva105/python/en_cok_satanlar.py

Karmaşıklık: n satır, m farklı ürün için sayım O(n), en büyük K için O(m log K).
Tümünü sıralamak O(m log m) olurdu; K küçükse yığın daha verimlidir.
"""

import csv
import heapq

K = 5

# %% 1) Karma tablo (dict): ürün -> toplam adet. Ekleme ve arama ortalama O(1)
satis = {}
with open("ornekler/veri/siparis_kalemleri.csv", encoding="utf-8") as f:
    for satir in csv.DictReader(f):
        urun = satir["urun_id"]
        satis[urun] = satis.get(urun, 0) + int(satir["adet"])

urun_adi = {}
with open("ornekler/veri/urunler.csv", encoding="utf-8") as f:
    for satir in csv.DictReader(f):
        urun_adi[satir["urun_id"]] = satir["urun_adi"]

# %% 2) K boyutlu en küçük-yığın (min-heap): tepede her zaman "listeye giren en zayıf" ürün durur
yigin = []
for urun, adet in satis.items():
    if len(yigin) < K:
        heapq.heappush(yigin, (adet, urun))
    elif adet > yigin[0][0]:
        heapq.heapreplace(yigin, (adet, urun))  # en zayıfı çıkar, yenisini ekle

# %% 3) Yığındaki K ürünü büyükten küçüğe sırala ve yazdır
print(f"{len(satis)} farklı ürün içinde en çok satan {K} ürün:")
for sira, (adet, urun) in enumerate(sorted(yigin, reverse=True), start=1):
    print(f"{sira}. {urun} {urun_adi[urun]:<25} {adet:>4} adet")
