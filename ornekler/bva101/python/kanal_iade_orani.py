"""BVA101 · Aynı problem üç dilde: satış kanalına göre iade oranı (Python).

Çalıştırma (depo kök klasöründen):
    python ornekler/bva101/python/kanal_iade_orani.py

Bilerek yalnızca dilin temel yapıları kullanıldı (değişken, koşul, döngü,
fonksiyon, sözlük, dosya okuma). Kütüphane kullanmadan problemi çözebilmek,
pandas gibi araçların arka planda ne yaptığını anlamanızı sağlar.
"""

import csv

DOSYA = "ornekler/veri/siparisler.csv"
ESIK = 0.10  # %10 ve üzeri iade oranı "dikkat" gerektirir


def oran_hesapla(pay: int, payda: int) -> float:
    """Payda sıfırsa 0 döndürür; böylece sıfıra bölme hatası oluşmaz."""
    if payda == 0:
        return 0.0
    return pay / payda


# %% 1) Dosyayı satır satır oku ve her kanal için say
sayac = {}  # Örnek yapı: {"Mobil": {"siparis": 120, "iade": 9}, ...}
with open(DOSYA, encoding="utf-8") as dosya:
    for satir in csv.DictReader(dosya):
        kanal = satir["kanal"]
        if kanal not in sayac:
            sayac[kanal] = {"siparis": 0, "iade": 0}
        sayac[kanal]["siparis"] += 1
        if satir["iade"] == "1":
            sayac[kanal]["iade"] += 1

# %% 2) Sonuçları tablo biçiminde yazdır
print(f"{'Kanal':<10}{'Sipariş':>9}{'İade':>7}{'Oran':>8}")
for kanal in sorted(sayac):
    s = sayac[kanal]
    oran = oran_hesapla(s["iade"], s["siparis"])
    uyari = "  <- DİKKAT" if oran >= ESIK else ""
    print(f"{kanal:<10}{s['siparis']:>9}{s['iade']:>7}{oran * 100:>7.1f}%{uyari}")

toplam_siparis = sum(s["siparis"] for s in sayac.values())
toplam_iade = sum(s["iade"] for s in sayac.values())
print(f"{'TOPLAM':<10}{toplam_siparis:>9}{toplam_iade:>7}{oran_hesapla(toplam_iade, toplam_siparis) * 100:>7.1f}%")
