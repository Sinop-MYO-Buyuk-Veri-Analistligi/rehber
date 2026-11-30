---
title: Açık Veri Setleri
description: Portfolyo ve pratik için Türkiye'den ve dünyadan açık veri kaynakları; derslere göre öneriler, lisans ve KVKK uyarıları.
---

# Açık Veri Setleri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Türkiye</span><span>Dünya</span><span>Lisansı okuyun</span></div>

- Portfolyonuzu kendinize özgü kılmak için rehberdeki yöntemleri **gerçek açık verilerle** uygulayın.
- Türkiye'den ve dünyadan güvenilir kaynaklar; her birinde ne bulunduğu ve hangi derse uyduğu tablolarda.
- Açık veri her şeye izin vermez: lisansı okuyun, kaynağı belirtin, kişisel veriye dikkat edin.
</div>

## Türkiye

<div class="grid cards kartlar" markdown>

-   **[TÜİK Veri Portalı](https://data.tuik.gov.tr/)**

    Nüfus, işgücü, enflasyon, turizm, bilişim kullanımı ve yüzlerce resmî istatistik

    BVA107 · BVA108 · BVA201 · BVA209

-   **[TCMB Elektronik Veri Dağıtım Sistemi (EVDS)](https://www.tcmb.gov.tr/)**

    Döviz kurları, faiz, fiyat endeksleri, ödemeler dengesi; zaman serileri ve API

    BVA108 · BVA109

-   **[EPİAŞ Şeffaflık Platformu](https://seffaflik.epias.com.tr/)**

    Saatlik elektrik tüketimi, üretim ve piyasa fiyatları

    BVA106 · BVA108 (enerji sektörü)

-   **[İBB Açık Veri Portalı](https://data.ibb.gov.tr/)**

    İstanbul'da toplu taşıma, trafik, su, otopark ve hava kalitesi verileri

    BVA106 · BVA108 · BVA209

-   **[İzmir Büyükşehir Açık Veri](https://acikveri.bizizmir.com/)**

    Ulaşım, çevre, kültür ve kent hizmetleri

    BVA201 · BVA209

-   **[ÖSYM ve YÖK Atlas](https://yokatlas.yok.gov.tr/)**

    Yükseköğretim programlarının kontenjan, yerleşme ve puan bilgileri

    BVA107 · BVA201

-   **[OpenStreetMap Türkiye](https://download.geofabrik.de/europe/turkey.html)**

    Yol, bina, işletme ve noktasal coğrafi veriler

    BVA105 (graf) · BVA106

</div>

## Dünya

<div class="grid cards kartlar" markdown>

-   **[Kaggle Datasets](https://www.kaggle.com/datasets)**

    Her alandan topluluk veri setleri ve örnek not defterleri

    Hepsi

-   **[UCI Machine Learning Repository](https://archive.ics.uci.edu/)**

    Klasik makine öğrenmesi veri setleri. Örneğin *Online Retail II* (e-ticaret, sepet analizi)

    BVA102 · BVA104

-   **[Hugging Face Datasets](https://huggingface.co/datasets)**

    Türkçe dahil metin, ses ve görüntü veri setleri

    BVA110 · BVA118 · BVA213

-   **[Dünya Bankası Açık Veri](https://data.worldbank.org/)**

    Ülke bazında ekonomi, eğitim, sağlık ve çevre göstergeleri

    BVA107 · BVA209

-   **[OECD Data Explorer](https://data-explorer.oecd.org/)**

    OECD ülkelerinin karşılaştırmalı istatistikleri

    BVA201 · BVA209

-   **[Eurostat](https://ec.europa.eu/eurostat)**

    Avrupa istatistikleri; Türkiye için de birçok gösterge

    BVA108 · BVA209

-   **[Our World in Data](https://ourworldindata.org/)**

    Enerji, sağlık, iklim ve teknoloji üzerine düzenlenmiş veri ve grafikler

    BVA119 · BVA209

-   **[NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)**

    New York taksi yolculukları; aylık Parquet dosyaları, milyonlarca satır

    BVA106 · BVA203

-   **[MovieLens](https://grouplens.org/datasets/movielens/)**

    Film puanları; öneri sistemleri için klasik veri

    BVA102 · BVA104

-   **[Google Dataset Search](https://datasetsearch.research.google.com/)**

    Web'deki veri setlerini arama motoru

    Hepsi

</div>

## Kendi verinizi üretmek

??? tip "Sentetik veri, anket ve web'den toplama"

    - **Sentetik veri:** Rehberdeki [`uret_veri.py`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/ornekler/veri/uret_veri.py) betiği, mevsimsellik, enflasyon ve kirli kayıtlar içeren gerçekçi bir veri setinin nasıl üretileceğini gösterir. Python'daki **Faker** kütüphanesi Türkçe ad ve adres üretebilir (`Faker("tr_TR")`).
    - **Anket:** Google Forms veya Microsoft Forms ile kendi anketinizi yapın ([BVA121](../dersler/1-yariyil/bva121-arastirma-yontem-ve-teknikleri.md)). Katılımcılara aydınlatma metni sunmayı unutmayın.
    - **Web'den veri toplama:** Sitenin kullanım koşullarına ve `robots.txt` dosyasına uyun. Mümkünse sitenin resmî API'sini kullanın.

## Lisans ve etik uyarıları

!!! warning "Açık veri her şeye izin vermez"
    - **Lisansı okuyun:** CC BY (kaynak göstererek her tür kullanım), CC BY-NC (ticari olmayan kullanım), ODbL (OpenStreetMap: türetilen veritabanı da aynı lisansla paylaşılır) gibi farklı koşullar vardır.
    - **Kaynağı belirtin:** Portfolyo projelerinizde veri kaynağını, indirme tarihini ve lisansı README'ye yazın.
    - **Kişisel veriye dikkat:** "Herkese açık" sosyal medya verisi de kişisel veridir. Kullanıcı adlarını ve kişileri tanımlayan bilgileri yayımlamayın ([KVKK](../hukuk-ve-etik/kvkk.md)).
    - **Veri kartı yazın:** Veri setinin nasıl toplandığını, eksiklerini ve kimleri temsil etmediğini kısaca belgeleyin ([Yapay Zekâ Etiği](../hukuk-ve-etik/yapay-zeka-yasasi-ve-etik.md)).

## Kaynaklar

??? quote "Kaynakları göster (4)"

    - Wilkinson, M. D. ve diğ. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018. <https://doi.org/10.1038/sdata.2016.18>
    - Open Knowledge Foundation. *Open Definition 2.1*. <https://opendefinition.org/od/2.1/en/>
    - Creative Commons. *About CC Licenses*. <https://creativecommons.org/share-your-work/cclicenses/>
    - Gebru, T. ve diğ. (2021). Datasheets for Datasets. *Communications of the ACM*, 64(12), 86–92. <https://doi.org/10.1145/3458723>
