---
title: Ana Sayfa
description: Büyük Veri Analistliği ön lisans mezunları için sektör rehberi. 24 ders, aynı uygulamanın üç yaygın araçla çözümü, kariyer araçları, KVKK ve yapay zekâ etiği, 2016–2026 kaynakları.
hide:
  - navigation
---

# Büyük Veri Analistliği Rehberi

**Mezuniyet sonrası iş hayatında ihtiyaç duyacağınız bilgi, belge ve uygulamalar tek yerde.**

Bu rehber, Büyük Veri Analistliği ön lisans programındaki 24 dersin her biri için sade bir özet, sektörde kullanım örnekleri, Türkçe–İngilizce terim sözlüğü ve **aynı uygulamanın sektörde en çok kullanılan üç araçla çözümünü** sunar. Kodların tamamı depoda yer alır ve test edilmiştir.

<small>Hazırlayan: **Öğr. Gör. Veysel ÇİÇEK** · Özverili Yapay Zeka Kulübü. Sinop Üniversitesi Meslek Yüksekokulu Büyük Veri Analistliği programının dersleri esas alınarak hazırlanmıştır.</small>

!!! tip "Öğrenci topluluğumuz"
    Rehberdeki konuları atölyelerde birlikte uygulamak, proje ve yarışma takımlarına katılmak için programımızın öğrencilerinin kurduğu [**Özverili Yapay Zekâ Kulübü**](https://ozverili-yapay-zeka-kulubu.github.io/)'ne göz atın.

<div class="grid cards" markdown>

-   :material-rocket-launch:{ .lg .middle } **Başlarken**

    ---

    Rehberi nasıl kullanacağınız, gerekli programların kurulumu ve tüm örneklerin kullandığı ortak veri seti.

    [:octicons-arrow-right-24: Başlayın](baslarken/index.md)

-   :material-book-open-variant:{ .lg .middle } **Dersler**

    ---

    Üç yarıyılda 24 ders. Her derste aynı problem, sektördeki en yaygın üç araçla çözülür.

    [:octicons-arrow-right-24: Ders listesi](dersler/index.md)

-   :material-lightning-bolt:{ .lg .middle } **Kısa Yollar**

    ---

    Sık yapılan 10 işin Python, SQL, R ve Excel karşılıkları, klavye kısayolları, karar tabloları ve 24 dersin kopya kağıtları.

    [:octicons-arrow-right-24: Kısa yollar](kisa-yollar.md)

-   :material-briefcase-variant:{ .lg .middle } **Kariyer**

    ---

    Meslekler ve sektörler, sertifikalar, mülakat soruları, portfolyo ve işletmede mesleki eğitim.

    [:octicons-arrow-right-24: Kariyer rehberi](kariyer/index.md)

-   :material-scale-balance:{ .lg .middle } **Hukuk ve Etik**

    ---

    KVKK (7499 sayılı Kanun değişiklikleriyle), AB Yapay Zekâ Yasası takvimi ve sorumlu yapay zekâ.

    [:octicons-arrow-right-24: KVKK ve veri koruma](hukuk-ve-etik/kvkk.md)

-   :material-trending-up:{ .lg .middle } **Trendler 2026**

    ---

    Anket ve raporlarla dünyada ve Türkiye'de veri alanını şekillendiren eğilimler.

    [:octicons-arrow-right-24: Trendler](trendler.md)

-   :material-library:{ .lg .middle } **Kaynaklar**

    ---

    Açık veri setleri, araç seçiminin gerekçeleri, 2016–2026 kaynakçası ve birleşik TR–EN sözlük.

    [:octicons-arrow-right-24: Açık veri setleri](kaynaklar/acik-veri-setleri.md)

-   :material-notebook-outline:{ .lg .middle } **Colab Defterleri**

    ---

    Python örneklerini kurulum yapmadan tarayıcıda çalıştırın. İlk hücre depoyu ve veri setini indirir.

    [:octicons-arrow-right-24: Defter listesi](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/tree/main/notebooks)

</div>

## Bu rehberin yaklaşımı

| İlke | Ne anlama gelir? |
|---|---|
| **Bir problem, üç araç** | Aynı soruyu örneğin Excel, SPSS ve Python ile çözersiniz. Böylece aracı değil **yöntemi** öğrenir, iş ilanındaki araç ne olursa olsun uyum sağlarsınız. |
| **Ortak veri seti** | Örneklerin çoğu aynı hayali şirketin ([Karadeniz Ticaret](baslarken/ortak-veri-seti.md)) sentetik verisini kullanır. Bir dersin çıktısı sonraki dersin girdisi olur. |
| **Test edilmiş kod** | Kod örnekleri sayfalara doğrudan depodaki dosyalardan aktarılır ve otomatik olarak çalıştırılır. Çalıştıramadığımız örnekler (ücretli bulut, lisanslı yazılım vb.) açıkça belirtilir. |
| **Sade ama doğru** | Konular basitleştirilir, ancak akademik tanımlarla çelişmez. Terimlerin İngilizcesi parantez içinde verilir. |
| **Güncel kaynak** | Kaynaklar 2016–2026 dönemindendir: akademik yayınlar, resmî belgeler ve sektörden uygulayıcıların deneyimleri. |

## Hızlı başlangıç

=== "Tarayıcıda (kurulum yok)"

    1. Bir ders sayfası açın, örneğin [BVA101 Programlama Temelleri](dersler/1-yariyil/bva101-programlama-temelleri.md).
    2. Uygulama bölümündeki kodu kopyalayın veya [`notebooks/`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/tree/main/notebooks) klasöründeki defteri **Google Colab** ile açın.
    3. Defterin ilk hücresi depoyu ve veri setini otomatik indirir.

=== "Kendi bilgisayarınızda"

    ```bash
    git clone https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber.git
    cd rehber
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements-ornekler.txt
    python ornekler/bva101/python/kanal_iade_orani.py
    ```

    Ayrıntılar: [Kurulum](baslarken/kurulum.md).

!!! warning "Önemli not"
    Bu rehber, derslerin resmî izlencesinin yerine geçmez. Ders içeriği ve değerlendirme için dersin öğretim elemanının izlencesi esastır. Rehberdeki yazılım, sertifika ve mevzuat bilgileri **Kasım 2026** itibarıyla günceldir; zamanla değişebilir.
