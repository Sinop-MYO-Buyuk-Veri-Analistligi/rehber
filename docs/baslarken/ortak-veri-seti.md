---
title: Ortak Veri Seti — Karadeniz Ticaret
description: Rehberdeki örneklerin çoğunun kullandığı sentetik e-ticaret veri seti.
---

# Ortak Veri Seti: Karadeniz Ticaret

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Sentetik veri</span><span>11 dosya</span><span>18 il · 60 ürün</span></div>

- *Karadeniz Ticaret*: 18 ilde müşterisi olan, altı kategoride 60 ürün satan hayali bir çevrim içi mağaza; uygulamaların çoğu bu veriyi kullanır.
- Aynı veri her derste yeni bir soruyla ele alınır: temizleme, tahmin, pano. İş hayatında da böyledir.
- Kayıtlar tamamen yapaydır (`SEED = 42`): kişisel veri içermez, serbestçe paylaşılabilir.
</div>

??? info "Neden ortak veri seti?"

    Rehberdeki uygulamaların çoğu **aynı hayali şirketin** verisini kullanır. *Karadeniz Ticaret*, Türkiye'nin 18 ilinde müşterisi olan küçük bir çevrim içi mağazadır. Elektronikten yöresel gıdaya altı kategoride 60 ürün satar.

    Ortak veri setinin amacı **bağlamı korumaktır**. Programlama Temelleri'nde okuduğunuz sipariş dosyasını Veri Bilimi'nde temizler, Makine Öğrenmesi'nde müşteri kaybını tahmin etmek için kullanır, Veri Görselleştirme'de pano hâline getirirsiniz. İş hayatında da durum budur: aynı şirket verisi her gün farklı sorularla yeniden ele alınır.

    !!! info "Veriler tamamen yapaydır"
        Tüm kayıtlar `ornekler/veri/uret_veri.py` programıyla **rastgele üretilmiştir**; gerçek kişi veya kurumlarla ilgisi yoktur. Bu yüzden kişisel veri içermez ve [KVKK](../hukuk-ve-etik/kvkk.md) açısından serbestçe paylaşılabilir. Program sabit bir tohum (`SEED = 42`) kullandığı için her çalıştırmada birebir aynı dosyalar oluşur.

## Dosyalar

| Dosya | Satır | Ne içerir? | Hangi derslerde? |
|---|---:|---|---|
| `musteriler.csv` | 1.847 | Müşteri no, il, yaş, cinsiyet, kayıt tarihi, üyelik tipi | Hepsi |
| `musteriler_ham.csv` | 1.867 | Aynı tablonun **kirli** hâli: eksik yaş, aykırı değer, yazım hatası, karışık tarih biçimi, kopya satır | BVA103, BVA201, BVA207 |
| `urunler.csv` | 60 | Ürün no, ad, kategori, 2024 Ocak liste fiyatı, maliyet oranı | Hepsi |
| `siparisler.csv` | 11.103 | Sipariş no, müşteri, tarih (2024–2025), kanal, ödeme, kargo süresi, iade | Hepsi |
| `siparis_kalemleri.csv` | 19.939 | Siparişteki ürünler: adet, birim fiyat, indirim, satır tutarı | Hepsi |
| `musteri_kayip.csv` | 970 | Müşteri başına özet özellikler ve **kayıp (churn)** etiketi | BVA104, BVA207, BVA213 |
| `aylik_satis.csv` | 24 | 2024-01 … 2025-12 aylık ciro ve sipariş sayısı | BVA108, BVA209 |
| `aylik_satis_2026_ilk_ceyrek.csv` | 3 | 2026 Ocak–Mart gerçekleşen ciro (tahmini sınamak için) | BVA108 |
| `yorumlar.csv` | 3.000 | Türkçe ürün yorumları, 1–5 puan, duygu etiketi | BVA110, BVA118 |
| `sosyal_ag_kenarlar.csv` | 202 | Sosyal medya hesapları arası etkileşimler | BVA205 |
| `sosyal_ag_hesaplar.csv` | 80 | Hesap adı, topluluk, takipçi sayısı | BVA205 |

## Tablolar arası ilişki

```mermaid
erDiagram
    MUSTERILER ||--o{ SIPARISLER : "verir"
    SIPARISLER ||--|{ SIPARIS_KALEMLERI : "içerir"
    URUNLER ||--o{ SIPARIS_KALEMLERI : "satılır"
    URUNLER ||--o{ YORUMLAR : "hakkında"
    MUSTERILER ||--o{ YORUMLAR : "yazar"
    MUSTERILER ||--o| MUSTERI_KAYIP : "özetlenir"
```

## Verinin içindeki "gerçek hayat" izleri

Veri rastgele üretilse de iş hayatındaki örüntüleri taşıyacak biçimde tasarlandı. Analiz yaparken bunları keşfetmeye çalışın:

??? tip "6 örüntüyü göster"

    - **Mevsimsellik:** Kasım (indirim günleri) ve aralık aylarında sipariş artar, şubatta düşer.
    - **Enflasyon:** Fiyatlar her ay ortalama yaklaşık %2,2 artar. Ciro artışının bir kısmı satış artışı değil, fiyat artışıdır. Reel ve nominal büyümeyi ayırt etmek önemli bir analist becerisidir.
    - **Kanal tercihi:** Genç müşteriler mobil uygulamayı daha çok kullanır.
    - **Kargo ve memnuniyet:** Uzak illerde kargo süresi uzar. Uzun kargo süresi düşük puan ve iade olasılığını artırır.
    - **İade:** Giyimde iade oranı belirgin biçimde yüksektir.
    - **Kayıp (churn) tanımı:** 2025'in ikinci yarısında en az bir sipariş verip 2026'nın ilk üç ayında hiç sipariş vermeyen müşteri "kayıp" (1) sayılır. Özellikler yalnızca 2025 sonuna kadarki veriden hesaplanır. Bu ayrım, modelin geleceği "görmesini" (veri sızıntısını) engeller.

??? tip "Verileri yeniden üretmek"
    ```bash
    python ornekler/veri/uret_veri.py
    ```
    Tohumu değiştirirseniz (`SEED = 7` gibi) aynı yapıda ama farklı değerlerde yeni bir veri seti elde edersiniz. Bu, sınıfta her öğrenciye farklı veri vermek için kullanışlıdır.

## Örnekleri çalıştırma kuralı

Bütün kod örnekleri **deponun kök klasöründen** çalıştırılacak biçimde yazılmıştır:

```bash
git clone https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber.git
cd rehber
python ornekler/bva101/python/siparis_ozeti.py
```

Kurulum ayrıntıları için [Kurulum](kurulum.md) sayfasına bakın.
