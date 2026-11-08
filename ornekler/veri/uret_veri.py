"""Karadeniz Ticaret — sentetik e-ticaret veri seti üreticisi.

Bu rehberdeki örneklerin çoğu aynı hayali şirketin verisini kullanır. Böylece bir
derste temizlediğiniz veriyi başka bir derste modelleyip görselleştirebilirsiniz.

* Tüm kayıtlar rastgele üretilmiştir; gerçek kişi ve kurumlarla ilgisi yoktur.
  Bu yüzden KVKK kapsamında kişisel veri içermez ve serbestçe paylaşılabilir.
* Aynı tohum (SEED) ile her çalıştırmada birebir aynı dosyalar oluşur.

Çalıştırma (depo kök klasöründen):
    python ornekler/veri/uret_veri.py
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
rng = np.random.default_rng(SEED)
KLASOR = Path(__file__).resolve().parent

BASLANGIC = pd.Timestamp("2024-01-01")
YAYIN_SONU = pd.Timestamp("2025-12-31")      # yayımlanan siparişlerin son günü
GOZLEM_SONU = pd.Timestamp("2026-03-31")     # yalnızca "kayıp" etiketini üretmek için

# ---------------------------------------------------------------------------
# 1) Şehirler: (ağırlık, ortalama kargo günü)
# ---------------------------------------------------------------------------
SEHIRLER = {
    "İstanbul": (0.25, 1.6), "Ankara": (0.10, 2.0), "İzmir": (0.08, 2.1),
    "Bursa": (0.05, 1.9), "Antalya": (0.05, 2.6), "Konya": (0.04, 2.5),
    "Adana": (0.04, 2.8), "Gaziantep": (0.035, 3.0), "Kayseri": (0.03, 2.7),
    "Samsun": (0.04, 2.6), "Trabzon": (0.03, 3.0), "Eskişehir": (0.025, 2.2),
    "Diyarbakır": (0.03, 3.4), "Sinop": (0.06, 2.9), "Kastamonu": (0.03, 2.8),
    "Erzurum": (0.025, 3.5), "Van": (0.02, 3.8), "Muğla": (0.025, 2.7),
}
sehir_adlari = list(SEHIRLER)
sehir_agirlik = np.array([v[0] for v in SEHIRLER.values()])
sehir_agirlik = sehir_agirlik / sehir_agirlik.sum()
sehir_kargo = {k: v[1] for k, v in SEHIRLER.items()}

# ---------------------------------------------------------------------------
# 2) Ürünler: kategori -> [(ürün adı, 2024 Ocak liste fiyatı TL)]
# ---------------------------------------------------------------------------
KATALOG = {
    "Elektronik": [
        ("Kablosuz Kulaklık", 1450), ("Akıllı Saat", 3900), ("Powerbank 20000 mAh", 950),
        ("Bluetooth Hoparlör", 1650), ("USB-C Şarj Adaptörü", 420), ("Kablosuz Mouse", 380),
        ("Mekanik Klavye", 1850), ("Web Kamerası", 1250), ("Tablet Kılıfı", 290),
        ("Akıllı Priz", 340),
    ],
    "Gıda": [
        ("Fındık Ezmesi 350 g", 165), ("Organik Çay 500 g", 210), ("Kestane Balı 460 g", 390),
        ("Kuru İncir 500 g", 175), ("Karadeniz Tereyağı 500 g", 240), ("Sızma Zeytinyağı 1 L", 420),
        ("Antep Fıstığı 250 g", 310), ("Kahve Çekirdeği 1 kg", 560), ("Pekmez 700 g", 120),
        ("Mısır Unu 1 kg", 55),
    ],
    "Ev & Yaşam": [
        ("Termos 750 ml", 520), ("Nevresim Takımı", 1100), ("Bambu Kesme Tahtası", 260),
        ("Döküm Tava 28 cm", 980), ("Aroma Difüzörü", 640), ("Masa Lambası", 720),
        ("Pamuk Havlu Seti", 680), ("Cam Saklama Kabı Seti", 450), ("Kapı Paspası", 190),
        ("Duvar Saati", 410),
    ],
    "Kitap & Kırtasiye": [
        ("Veri Bilimine Giriş Kitabı", 260), ("Python Programlama Kitabı", 320),
        ("İstatistik Çalışma Kitabı", 230), ("Not Defteri A5", 75), ("Kalem Seti 12'li", 95),
        ("Masaüstü Planlayıcı", 140), ("Roman (Karton Kapak)", 150), ("Kurşun Kalem Seti", 60),
        ("Dosya Klasörü", 45), ("Çizim Defteri A4", 85),
    ],
    "Giyim": [
        ("Polar Mont", 1350), ("Yağmurluk", 990), ("Pamuk Tişört", 290), ("Eşofman Altı", 480),
        ("Yün Atkı", 320), ("Spor Çorap 3'lü", 120), ("Kot Pantolon", 890), ("Kapüşonlu Sweatshirt", 720),
        ("Bere", 180), ("Deri Eldiven", 450),
    ],
    "Spor & Outdoor": [
        ("Yoga Matı", 420), ("Kamp Sandalyesi", 760), ("Trekking Batonu", 650), ("Matara 1 L", 260),
        ("Direnç Bandı Seti", 230), ("Kamp Feneri", 340), ("Sırt Çantası 30 L", 1150),
        ("Uyku Tulumu", 1480), ("Atlama İpi", 110), ("Dambıl Seti 2x5 kg", 980),
    ],
}
MALIYET_ORANI = {"Elektronik": 0.72, "Gıda": 0.58, "Ev & Yaşam": 0.55,
                 "Kitap & Kırtasiye": 0.50, "Giyim": 0.48, "Spor & Outdoor": 0.56}
IADE_OLASILIGI = {"Elektronik": 0.06, "Gıda": 0.01, "Ev & Yaşam": 0.04,
                  "Kitap & Kırtasiye": 0.02, "Giyim": 0.13, "Spor & Outdoor": 0.05}
kategoriler = list(KATALOG)

urun_satirlari = []
for k_no, (kategori, urunler) in enumerate(KATALOG.items()):
    for u_no, (ad, fiyat) in enumerate(urunler):
        urun_satirlari.append({
            "urun_id": f"U{k_no + 1}{u_no + 1:02d}",
            "urun_adi": ad,
            "kategori": kategori,
            "liste_fiyati_2024_01": float(fiyat),
            "birim_maliyet_orani": MALIYET_ORANI[kategori],
        })
urunler = pd.DataFrame(urun_satirlari)

# ---------------------------------------------------------------------------
# 3) Müşteriler
# ---------------------------------------------------------------------------
N_MUSTERI = 2000
kayit_gunleri = rng.integers(0, (GOZLEM_SONU - pd.Timestamp("2023-01-01")).days, N_MUSTERI)
musteriler = pd.DataFrame({
    "musteri_id": [f"M{i:04d}" for i in range(1, N_MUSTERI + 1)],
    "sehir": rng.choice(sehir_adlari, size=N_MUSTERI, p=sehir_agirlik),
    "yas": np.clip(rng.normal(36, 11, N_MUSTERI), 18, 75).round().astype(int),
    "cinsiyet": rng.choice(["K", "E"], size=N_MUSTERI),
    "kayit_tarihi": pd.Timestamp("2023-01-01") + pd.to_timedelta(kayit_gunleri, unit="D"),
    "uyelik": rng.choice(["Standart", "Premium"], size=N_MUSTERI, p=[0.85, 0.15]),
})
# Gizli (yayımlanmayan) davranış değişkenleri
baglilik = rng.beta(2.0, 2.2, N_MUSTERI) + np.where(musteriler["uyelik"] == "Premium", 0.15, 0.0)
baglilik = np.clip(baglilik, 0.02, 1.0)
favori_kategori = rng.choice(kategoriler, size=N_MUSTERI, p=[0.22, 0.20, 0.18, 0.12, 0.16, 0.12])

# ---------------------------------------------------------------------------
# 4) Siparişler (2024-01-01 .. 2026-03-31 arası simüle edilir)
# ---------------------------------------------------------------------------
AY_CARPANI = {1: 0.90, 2: 0.85, 3: 0.95, 4: 1.00, 5: 1.00, 6: 0.95, 7: 0.90,
              8: 0.92, 9: 1.00, 10: 1.05, 11: 1.65, 12: 1.30}
AYLIK_ENFLASYON = 0.022   # fiyatlara ayda ~%2,2 nominal artış (sadeleştirilmiş varsayım)

siparis_kayitlari = []
kalem_kayitlari = []
sip_no = 0
gun_sayisi = (GOZLEM_SONU - BASLANGIC).days + 1

for i in range(N_MUSTERI):
    m = musteriler.iloc[i]
    aktif_bas = max(BASLANGIC, m["kayit_tarihi"])
    # Müşterinin "bırakma" anı: bağlılık düştükçe daha erken
    ort_omur_gun = 250 + 1400 * baglilik[i] ** 1.3
    birakma = aktif_bas + pd.Timedelta(days=float(rng.exponential(ort_omur_gun)))
    aylik_oran = 0.35 + 1.5 * baglilik[i] ** 2
    gunluk_oran = aylik_oran / 30.0
    gun = aktif_bas
    while True:
        bekleme = rng.exponential(1.0 / gunluk_oran)
        gun = gun + pd.Timedelta(days=float(bekleme))
        if gun > GOZLEM_SONU or gun > birakma:
            break
        # mevsimsellik: düşük çarpanlı aylarda bazı siparişleri ele
        if rng.random() > AY_CARPANI[gun.month] / 1.65:
            continue
        sip_no += 1
        sid = f"S{sip_no:06d}"
        tarih = gun.normalize()
        yas = m["yas"]
        p_mobil = 0.65 if yas < 30 else (0.45 if yas < 45 else 0.25)
        kanal = rng.choice(["Mobil", "Web", "Pazaryeri"], p=[p_mobil, 0.75 - p_mobil, 0.25])
        odeme = rng.choice(["Kredi Kartı", "Banka Kartı", "Havale/EFT", "Kapıda Ödeme"],
                           p=[0.56, 0.20, 0.09, 0.15])
        kargo_gun = int(np.clip(rng.poisson(sehir_kargo[m["sehir"]]) + 1, 1, 9))
        kampanya = tarih.month == 11 or (tarih.month == 12 and tarih.day <= 10)
        n_kalem = int(min(rng.geometric(0.55), 5))
        iade_var = 0
        for _ in range(n_kalem):
            kat = favori_kategori[i] if rng.random() < 0.55 else rng.choice(kategoriler)
            aday = urunler[urunler["kategori"] == kat]
            u = aday.iloc[rng.integers(0, len(aday))]
            ay_farki = (tarih.year - 2024) * 12 + tarih.month - 1
            fiyat = u["liste_fiyati_2024_01"] * (1 + AYLIK_ENFLASYON) ** ay_farki
            fiyat = round(fiyat * rng.uniform(0.97, 1.03), 2)
            indirim = rng.choice([0.0, 0.05, 0.10, 0.20],
                                 p=[0.35, 0.25, 0.25, 0.15] if kampanya else [0.70, 0.15, 0.10, 0.05])
            adet = int(rng.choice([1, 1, 1, 2, 2, 3]))
            if rng.random() < IADE_OLASILIGI[kat] + (0.03 if kargo_gun >= 5 else 0):
                iade_var = 1
            kalem_kayitlari.append({
                "siparis_id": sid, "urun_id": u["urun_id"], "adet": adet,
                "birim_fiyat": fiyat, "indirim_orani": indirim,
            })
        siparis_kayitlari.append({
            "siparis_id": sid, "musteri_id": m["musteri_id"], "siparis_tarihi": tarih,
            "kanal": kanal, "odeme_yontemi": odeme, "kargo_suresi_gun": kargo_gun, "iade": iade_var,
        })

siparisler_tum = pd.DataFrame(siparis_kayitlari).sort_values(["siparis_tarihi", "siparis_id"])
kalemler_tum = pd.DataFrame(kalem_kayitlari)

# Yayımlanacak kısım: 2025 sonuna kadar
siparisler = siparisler_tum[siparisler_tum["siparis_tarihi"] <= YAYIN_SONU].reset_index(drop=True)
kalemler = kalemler_tum[kalemler_tum["siparis_id"].isin(siparisler["siparis_id"])].reset_index(drop=True)
kalemler["satir_tutari"] = (kalemler["adet"] * kalemler["birim_fiyat"] * (1 - kalemler["indirim_orani"])).round(2)

# ---------------------------------------------------------------------------
# 5) Müşteri kayıp (churn) tablosu — özellikler 2025 sonuna kadar, etiket 2026 Q1'den.
#    Tanım: 2025 H2'de aktif olup 2026 Ocak–Mart arasında hiç sipariş vermeyen müşteri = kayıp (1)
# ---------------------------------------------------------------------------
sip_kalem = siparisler.merge(
    kalemler.groupby("siparis_id", as_index=False)["satir_tutari"].sum(), on="siparis_id")
ozet = sip_kalem.groupby("musteri_id").agg(
    siparis_sayisi=("siparis_id", "count"),
    toplam_harcama=("satir_tutari", "sum"),
    son_siparis=("siparis_tarihi", "max"),
    iade_orani=("iade", "mean"),
    ort_kargo_gun=("kargo_suresi_gun", "mean"),
    mobil_orani=("kanal", lambda s: (s == "Mobil").mean()),
).reset_index()
gelecek = siparisler_tum[(siparisler_tum["siparis_tarihi"] > YAYIN_SONU)]
gelecek_alici = set(gelecek["musteri_id"])

kayip = musteriler[musteriler["kayit_tarihi"] <= pd.Timestamp("2025-09-30")].merge(ozet, on="musteri_id", how="inner")
kayip["kayit_suresi_gun"] = (YAYIN_SONU - kayip["kayit_tarihi"]).dt.days
kayip["son_siparisten_gun"] = (YAYIN_SONU - kayip["son_siparis"]).dt.days
kayip["ort_sepet"] = (kayip["toplam_harcama"] / kayip["siparis_sayisi"]).round(2)
kayip["toplam_harcama"] = kayip["toplam_harcama"].round(2)
kayip["iade_orani"] = kayip["iade_orani"].round(3)
kayip["ort_kargo_gun"] = kayip["ort_kargo_gun"].round(2)
kayip["mobil_orani"] = kayip["mobil_orani"].round(3)
kayip["kayip"] = (~kayip["musteri_id"].isin(gelecek_alici)).astype(int)
# Yalnızca 2025'in ikinci yarısında en az bir sipariş vermiş "aktif" müşteriler
kayip = kayip[kayip["son_siparis"] >= pd.Timestamp("2025-07-01")]
kayip = kayip[["musteri_id", "sehir", "yas", "cinsiyet", "uyelik", "kayit_suresi_gun",
               "siparis_sayisi", "toplam_harcama", "ort_sepet", "son_siparisten_gun",
               "iade_orani", "ort_kargo_gun", "mobil_orani", "kayip"]]

# ---------------------------------------------------------------------------
# 6) Aylık satış (zaman serisi) + 2026 Q1 gerçekleşen (tahmin kontrolü için)
# ---------------------------------------------------------------------------
def aylik_ciro(sip: pd.DataFrame, kal: pd.DataFrame) -> pd.DataFrame:
    kal = kal.copy()
    kal["satir_tutari"] = (kal["adet"] * kal["birim_fiyat"] * (1 - kal["indirim_orani"])).round(2)
    df = kal.merge(sip[["siparis_id", "siparis_tarihi"]], on="siparis_id")
    df["ay"] = df["siparis_tarihi"].dt.to_period("M").dt.to_timestamp()
    out = df.groupby("ay", as_index=False).agg(ciro_tl=("satir_tutari", "sum"),
                                               siparis_sayisi=("siparis_id", "nunique"))
    out["ciro_tl"] = out["ciro_tl"].round(2)
    out["ay"] = out["ay"].dt.strftime("%Y-%m")
    return out

aylik = aylik_ciro(siparisler, kalemler)
gelecek_kalem = kalemler_tum[kalemler_tum["siparis_id"].isin(gelecek["siparis_id"])]
aylik_2026 = aylik_ciro(gelecek, gelecek_kalem)

# ---------------------------------------------------------------------------
# 7) Ürün yorumları (doğal dil işleme için)
# ---------------------------------------------------------------------------
OLUMLU = ["Ürün beklediğimden çok daha iyi çıktı.", "Kargo çok hızlı geldi, teşekkürler.",
          "Kalitesi gerçekten harika, herkese tavsiye ederim.", "Fiyatına göre çok başarılı.",
          "Paketleme özenliydi, ürün sağlam ulaştı.", "İkinci kez alıyorum, yine memnun kaldım.",
          "Tam açıklamada yazdığı gibi, çok beğendim.", "Annem için aldım, çok sevdi."]
OLUMSUZ = ["Ürün açıklamadaki gibi değil, hayal kırıklığı.", "Kargo çok geç geldi, kutu ezilmişti.",
           "Kalitesi çok kötü, iade etmek zorunda kaldım.", "Fiyatına değmez, tavsiye etmem.",
           "İki gün kullandım, bozuldu.", "Satıcı ilgilenmedi, bir daha almam.",
           "Beden/ölçü tablosu yanlış, hiç uymadı.", "Eksik parça çıktı, çok sinir bozucu."]
NOTR = ["Ürün idare eder, ne iyi ne kötü.", "Kargo normal sürede geldi.",
        "Fiyatı biraz yüksek ama işimi görüyor.", "Beklediğim gibi, ekstra bir özelliği yok.",
        "Rengi fotoğraftakinden biraz farklı.", "Kullanışlı ama daha iyisi olabilirdi."]
KATEGORI_EK = {
    "Elektronik": ["Şarjı uzun gidiyor.", "Bağlantı sorunu yaşamadım.", "Ses kalitesi beklentimi karşıladı."],
    "Gıda": ["Tadı çok güzel, taze geldi.", "Son kullanma tarihi uzundu.", "Lezzeti köydeki gibi."],
    "Ev & Yaşam": ["Evime çok yakıştı.", "Malzemesi sağlam görünüyor.", "Kurulumu kolaydı."],
    "Kitap & Kırtasiye": ["Sayfaları kaliteli.", "Konular anlaşılır anlatılmış.", "Öğrenciler için ideal."],
    "Giyim": ["Kumaşı yumuşak.", "Kalıbı tam oturdu.", "Yıkamadan sonra çekmedi."],
    "Spor & Outdoor": ["Kampta çok işime yaradı.", "Hafif ve dayanıklı.", "Antrenmanlarda kullanıyorum."],
}

yorum_kayitlari = []
rng_yorum = np.random.default_rng(SEED + 1)
orneklem = kalemler.merge(siparisler[["siparis_id", "musteri_id", "siparis_tarihi", "kargo_suresi_gun", "iade"]],
                          on="siparis_id").merge(urunler[["urun_id", "kategori"]], on="urun_id")
orneklem = orneklem.sample(n=3000, random_state=SEED).reset_index(drop=True)
for j, r in orneklem.iterrows():
    taban = 4.3 - 0.25 * max(r["kargo_suresi_gun"] - 3, 0) - 2.2 * r["iade"] + rng.normal(0, 0.9)
    puan = int(np.clip(round(taban), 1, 5))
    if puan >= 4:
        cumleler = list(rng.choice(OLUMLU, size=2, replace=False))
        etiket = "olumlu"
    elif puan == 3:
        cumleler = list(rng.choice(NOTR, size=2, replace=False))
        etiket = "nötr"
    else:
        cumleler = list(rng.choice(OLUMSUZ, size=2, replace=False))
        etiket = "olumsuz"
    if rng.random() < 0.6:
        cumleler.append(str(rng.choice(KATEGORI_EK[r["kategori"]])))
    # Gerçekçilik: yorumların bir kısmı karışık duygu içerir ("kargo hızlı ama ürün kötü").
    # Ayrı bir rastgele üreteç kullanılır; böylece diğer tablolar değişmez.
    if rng_yorum.random() < 0.30:
        diger = {"olumlu": OLUMSUZ + NOTR, "nötr": OLUMLU + OLUMSUZ, "olumsuz": OLUMLU + NOTR}[etiket]
        cumleler[1] = str(rng_yorum.choice(diger))
    metin = " ".join(cumleler)
    if rng.random() < 0.08:          # gerçekçilik için küçük harf / yazım gürültüsü
        metin = metin.lower().replace("ı", "i").replace("ş", "s")
    yorum_kayitlari.append({
        "yorum_id": f"Y{j + 1:05d}", "urun_id": r["urun_id"], "musteri_id": r["musteri_id"],
        "tarih": (r["siparis_tarihi"] + pd.Timedelta(days=int(r["kargo_suresi_gun"]) + int(rng.integers(1, 10)))).date(),
        "puan": puan, "yorum": metin, "duygu": etiket,
    })
yorumlar = pd.DataFrame(yorum_kayitlari)

# ---------------------------------------------------------------------------
# 8) Sosyal ağ (stokastik blok modeli): 4 topluluk, 80 hesap
# ---------------------------------------------------------------------------
TOPLULUKLAR = ["Teknoloji", "Gastronomi", "Spor", "Kitap"]
hesaplar = []
for t_no, t in enumerate(TOPLULUKLAR):
    for k in range(20):
        hesaplar.append({"hesap": f"@{t.lower()[:4]}_{k + 1:02d}", "topluluk": t,
                         "takipci": int(rng.lognormal(6.0, 1.2))})
hesaplar = pd.DataFrame(hesaplar)
ag_kayit = []
for a in range(len(hesaplar)):
    for b in range(a + 1, len(hesaplar)):
        ayni = hesaplar.loc[a, "topluluk"] == hesaplar.loc[b, "topluluk"]
        p = 0.22 if ayni else 0.012
        if rng.random() < p:
            ag_kayit.append({"kaynak": hesaplar.loc[a, "hesap"], "hedef": hesaplar.loc[b, "hesap"],
                             "etkilesim_sayisi": int(rng.integers(1, 15))})
# Topluluklar arası birkaç "köprü" hesap
kopruler = [("@tekn_01", "@gast_01"), ("@tekn_01", "@spor_01"), ("@tekn_01", "@kita_01"),
            ("@gast_05", "@spor_05"), ("@kita_03", "@spor_07")]
for a, b in kopruler:
    ag_kayit.append({"kaynak": a, "hedef": b, "etkilesim_sayisi": int(rng.integers(5, 20))})
sosyal_ag = pd.DataFrame(ag_kayit).drop_duplicates(subset=["kaynak", "hedef"])

# ---------------------------------------------------------------------------
# 9) "Ham" (kirli) müşteri dosyası — veri temizleme alıştırmaları için
# ---------------------------------------------------------------------------
ham = musteriler[musteriler["kayit_tarihi"] <= YAYIN_SONU].copy().reset_index(drop=True)
ham["kayit_tarihi"] = ham["kayit_tarihi"].dt.strftime("%Y-%m-%d")
ham["yas"] = ham["yas"].astype("float")
eksik = rng.choice(len(ham), size=45, replace=False)
ham.loc[eksik, "yas"] = np.nan
aykiri = rng.choice(len(ham), size=6, replace=False)
ham.loc[aykiri, "yas"] = [140, 0, 999, -5, 210, 7]
yazim = rng.choice(len(ham), size=60, replace=False)
for idx in yazim:
    s = ham.loc[idx, "sehir"]
    ham.loc[idx, "sehir"] = rng.choice([s.upper(), s.lower(), f" {s} ", s.replace("İ", "I")])
tarih_bozuk = rng.choice(len(ham), size=25, replace=False)
for idx in tarih_bozuk:
    y, a, g = ham.loc[idx, "kayit_tarihi"].split("-")
    ham.loc[idx, "kayit_tarihi"] = f"{g}.{a}.{y}"
ham = pd.concat([ham, ham.sample(n=20, random_state=SEED)], ignore_index=True)  # kopya satırlar
ham = ham.sample(frac=1, random_state=SEED).reset_index(drop=True)

# ---------------------------------------------------------------------------
# 10) Yaz
# ---------------------------------------------------------------------------
musteriler_out = musteriler[musteriler["kayit_tarihi"] <= YAYIN_SONU].copy()
musteriler_out["kayit_tarihi"] = musteriler_out["kayit_tarihi"].dt.strftime("%Y-%m-%d")
siparisler_out = siparisler.copy()
siparisler_out["siparis_tarihi"] = siparisler_out["siparis_tarihi"].dt.strftime("%Y-%m-%d")

dosyalar = {
    "musteriler.csv": musteriler_out,
    "musteriler_ham.csv": ham,
    "urunler.csv": urunler,
    "siparisler.csv": siparisler_out,
    "siparis_kalemleri.csv": kalemler,
    "musteri_kayip.csv": kayip,
    "aylik_satis.csv": aylik,
    "aylik_satis_2026_ilk_ceyrek.csv": aylik_2026,
    "yorumlar.csv": yorumlar,
    "sosyal_ag_kenarlar.csv": sosyal_ag,
    "sosyal_ag_hesaplar.csv": hesaplar,
}
for ad, df in dosyalar.items():
    df.to_csv(KLASOR / ad, index=False, encoding="utf-8")
    print(f"{ad:38s} {len(df):>7,d} satır")
