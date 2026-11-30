---
title: BVA102 Veri Madenciliği
description: Kümeleme, birliktelik kuralları, sınıflandırma ve aykırı değer tespiti; RFM tabanlı müşteri segmentasyonu Python, R ve KNIME ile.
---

# BVA102 · Veri Madenciliği

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">2. yarıyıl · Zorunlu</span><span>5 AKTS</span><span>Python (scikit-learn) · R · KNIME</span></div>

- Büyük veride kümeler, birliktelikler ve aykırı değerler gibi örüntüleri bul.
- **Uygulama:** RFM ve k-ortalamalarla müşteri segmentasyonu Python, R ve KNIME ile.
- Segmentleri kampanya önerisine, yani iş diline çevir.

<p class="pc">Program çıktılarına katkı: PÇ5, PÇ12 · ardından PÇ1, PÇ3, PÇ4, PÇ9, PÇ11</p>
</div>

## Ders neyi öğretir?

**Veri madenciliği**, büyük veri kümelerinde önceden bilinmeyen, geçerli ve işe yarar örüntüleri bulma sürecidir. Literatürde "veritabanlarında bilgi keşfi" (*KDD, Knowledge Discovery in Databases*) sürecinin modelleme adımı olarak da tanımlanır (Han, Pei ve Tong, 2022). Dört temel görev vardır:

| Görev | Soru | Tipik algoritma | Öğrenme türü |
|---|---|---|---|
| **Kümeleme** (clustering) | Hangi müşteriler birbirine benziyor? | k-ortalamalar, hiyerarşik, DBSCAN | Denetimsiz |
| **Birliktelik kuralları** (association rules) | Hangi ürünler birlikte alınıyor? | Apriori, FP-Growth | Denetimsiz |
| **Sınıflandırma / tahmin** | Bu müşteri ayrılacak mı? | Karar ağacı, lojistik regresyon | Denetimli ([BVA104](bva104-makine-ogrenmesinin-temelleri.md)) |
| **Aykırı değer tespiti** (anomaly detection) | Bu işlem olağan dışı mı? | Isolation Forest, z-puanı | Çoğunlukla denetimsiz |

??? info "k-ortalamalar (k-means) nasıl çalışır?"

    1. *k* adet başlangıç merkezi seç.
    2. Her noktayı en yakın merkeze ata.
    3. Her kümenin merkezini, o kümedeki noktaların ortalaması olarak güncelle.
    4. Atamalar değişmeyene kadar 2. ve 3. adımları tekrarla.

    Algoritma, **küme içi kareler toplamını** (*inertia*) küçültür. Uzaklık temelli olduğu için değişkenlerin **aynı ölçeğe** getirilmesi (standartlaştırma) şarttır. Aksi hâlde TL cinsinden harcama, gün cinsinden süreyi ezer.

??? info "RFM: pazarlamanın en sade segmentasyon çerçevesi"

    - **R — Recency (yakınlık):** Son alışverişten bu yana kaç gün geçti? (Az olması iyi.)
    - **F — Frequency (sıklık):** Kaç kez alışveriş yaptı?
    - **M — Monetary (parasal değer):** Toplam ne kadar harcadı?

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Uygulama | Görev |
    |---|---|---|
    | Perakende / e-ticaret | Müşteri segmentasyonu, "birlikte alınanlar" önerisi | Kümeleme, birliktelik |
    | Bankacılık | Kredi kartı dolandırıcılık tespiti | Aykırı değer tespiti |
    | Telekom | Abone segmentleri, tarife önerisi | Kümeleme |
    | Sağlık | Benzer hasta profillerinin gruplanması | Kümeleme |
    | Üretim | Sensör verisinde arıza öncesi sinyaller | Aykırı değer tespiti |
    | Sigorta | Şüpheli hasar dosyalarının işaretlenmesi | Sınıflandırma + aykırı değer |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (10 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Denetimsiz öğrenme | Unsupervised learning | Etiket olmadan örüntü bulma |
    | Küme merkezi | Centroid | Kümenin ortalama noktası |
    | Öklid uzaklığı | Euclidean distance | İki nokta arasındaki düz uzaklık |
    | Küme içi kareler toplamı | Inertia / WCSS | Kümelerin sıkılığı |
    | Dirsek yöntemi | Elbow method | Uygun k'yı seçme yöntemi |
    | Siluet katsayısı | Silhouette score | Kümelerin ayrışma kalitesi (−1 ile 1 arası) |
    | Destek / güven / kaldıraç | Support / confidence / lift | Birliktelik kuralı ölçüleri |
    | Sık öğe kümesi | Frequent itemset | Birlikte sık görülen ürünler |
    | Standartlaştırma | Standardization (z-score) | Ortalama 0, std. sapma 1 yapma |
    | Segment | Segment | İş anlamı verilmiş müşteri grubu |

## Uygulama: aynı problem, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva102_rfm_kumeleme.ipynb) Python örneğini tarayıcıda çalıştırın: [`rfm_kumeleme`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva102_rfm_kumeleme.ipynb)

!!! question "Problem"
    Pazarlama ekibi müşterilere aynı e-postayı gönderiyor ve farklı gruplara farklı kampanya yapmak istiyor.

    1. 2025-12-31 itibarıyla her müşteri için **R, F ve M** değerlerini hesaplayın (1.567 müşteri).
    2. Çarpık dağılımlar için `log(1 + x)` dönüşümü uygulayıp değişkenleri **standartlaştırın**.
    3. **k = 4** küme ile k-ortalamalar uygulayın ve her kümenin profilini çıkarın.
    4. Kümeleri iş diline çevirin ve her birine bir aksiyon önerin.

    Python ve R sonuçlarının birebir aynı çıkması için başlangıç merkezleri rastgele değil, verinin yüzdeliklerinden seçildi ve iki dilde de Lloyd algoritması kullanıldı.

=== "Python (scikit-learn)"

    ```python
    --8<-- "ornekler/bva102/python/rfm_kumeleme.py"
    ```

=== "R"

    ```r
    --8<-- "ornekler/bva102/r/rfm_kumeleme.R"
    ```

=== "KNIME"

    **KNIME Analytics Platform** ücretsiz, açık kaynaklı ve kod yazmadan "düğüm" (*node*) bağlayarak analiz yapılan bir araçtır. İndirme: <https://www.knime.com/downloads>

    İş akışı (soldan sağa düğümler):

    ```mermaid
    flowchart LR
        A[CSV Reader<br/>siparisler.csv] --> C[Joiner<br/>siparis_id]
        B[CSV Reader<br/>siparis_kalemleri.csv] --> D[GroupBy<br/>siparis_id: Sum satir_tutari]
        D --> C
        C --> E[GroupBy<br/>musteri_id: Max tarih, Count, Sum]
        E --> F[Date&Time Difference<br/>recency gün]
        F --> G[Math Formula<br/>ln 1+x]
        G --> H[Normalizer<br/>Z-Score]
        H --> I[k-Means<br/>k = 4]
        I --> J[GroupBy<br/>küme profili: Median]
        I --> K[Scatter Plot<br/>renk = küme]
    ```

    **Adımlar:**

    1. İki **CSV Reader** düğümüyle `siparisler.csv` ve `siparis_kalemleri.csv` dosyalarını okuyun. Karakter kodlamasını *UTF-8* seçin.
    2. Kalemleri **GroupBy** ile `siparis_id` bazında toplayın (*Aggregation: Sum* `satir_tutari`). **Joiner** ile siparişlere bağlayın.
    3. İkinci **GroupBy** düğümünde `musteri_id`'ye göre gruplayın: `siparis_tarihi` *Maximum*, `siparis_id` *Count*, `satir_tutari` *Sum*.
    4. **Date&Time Difference** ile son sipariş tarihi ile 2025-12-31 arasındaki gün farkını (recency) hesaplayın.
    5. **Math Formula** ile her sütuna `ln($sutun$ + 1)` uygulayın. **Normalizer** düğümünde *Z-Score* seçin.
    6. **k-Means** düğümünde *Number of clusters* = 4 yapın. KNIME de varsayılan olarak ilk k satırı başlangıç merkezi alır. Bu yüzden küme numaraları Python/R'dan farklı olabilir, ama profiller benzer çıkmalıdır.
    7. Sonuçları **GroupBy** (*Median*) ile profilleyin. **Color Manager + Scatter Plot** ile görselleştirin.

**Sonuç: dört müşteri segmenti** (Python ve R aynı kümeleri buldu)

| Segment (iş adı) | Müşteri | Recency (gün, ortanca) | Sipariş (ortanca) | Harcama (TL, ortanca) | Önerilen aksiyon |
|---|---:|---:|---:|---:|---|
| **Şampiyonlar** | 483 | 21 | 13 | 28.356 | Sadakat programı, yeni ürünlere erken erişim |
| **Risk altındaki değerliler** | 451 | 232 | 6 | 12.829 | "Sizi özledik" kampanyası, kişisel indirim |
| **Yeni / umut vadedenler** | 301 | 25 | 3 | 6.117 | Hoş geldin serisi, ikinci alışverişi teşvik |
| **Kayıp / tek seferlikler** | 332 | 418,5 | 1 | 1.785 | Düşük maliyetli yeniden kazanım; çok kaynak ayırmayın |

!!! info "Kümeleme sonuç değil, başlangıçtır"
    Algoritma yalnızca "birbirine benzeyen gruplar" verir. Segmentlere **ad koymak ve aksiyon belirlemek** analistin işidir. Bu adım alan bilgisi gerektirir. Kümelerin işe yarayıp yaramadığı da ancak kampanya sonuçlarıyla (A/B testi) anlaşılır.

??? tip "Kendiniz deneyin"
    1. **Dirsek yöntemi:** k = 2…10 için inertia değerini çizin. Kırılma noktası nerede?
    2. **Siluet katsayısı:** `sklearn.metrics.silhouette_score` ile k = 3, 4, 5'i karşılaştırın.
    3. Log dönüşümünü kaldırıp tekrar çalıştırın. Kümeler nasıl değişiyor? Neden?
    4. **Birliktelik kuralları:** Ortak veri setinde kategoriler arası güçlü bir birliktelik bulunmaz (her müşteri ağırlıkla tek kategoriden alışveriş yapacak biçimde üretildi). Gerçek sepet verisiyle denemek için UCI'daki **Online Retail II** veri setini (Chen, 2019) ve Python'da `mlxtend.frequent_patterns.apriori` fonksiyonunu kullanın.

??? info "Neden bu üç araç?"

    - **Python (scikit-learn):** Veri madenciliği ve makine öğrenmesinde en yaygın kütüphane. Programın ders içeriğinde Python ve R ile veri madenciliği yer alıyor.
    - **R:** İstatistiksel temelli madencilik ve görselleştirmede güçlü. `cluster`, `factoextra` ve `arules` gibi olgun paketlere sahip.
    - **KNIME:** Kod yazmadan, sürükle-bırak düğümlerle tekrarlanabilir iş akışı kurulur. İlaç, finans ve üretim sektörlerindeki analiz ekiplerinde yaygın, ücretsiz ve açık kaynaklıdır. Kod bilmeyen iş birimleriyle ortak çalışmayı kolaylaştırır.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Gömmelerle kümeleme:** Metin, görsel ve davranış verisi önce büyük modellerle vektörlere (gömmelere) dönüştürülüp sonra kümeleniyor. Örneğin müşteri yorumlarını konularına göre gruplamak bu yolla yapılıyor ([BVA110](bva110-dogal-dil-isleme.md)).
    - **Yapay zekâ ile segment yorumlama:** Küme profilleri dil modellerine verilip segmentlere ad ve kampanya önerisi ürettiriliyor. Sonucun iş bilgisiyle doğrulanması gerekiyor.
    - **Gerçek zamanlı anomali tespiti:** Ödeme sistemlerinde akış verisi üzerinde milisaniyeler içinde çalışan modeller standart hâle geldi.
    - **Gizliliği koruyan madencilik:** Diferansiyel gizlilik ve sentetik veri, kişisel veriyi açığa çıkarmadan örüntü paylaşmayı mümkün kılıyor.

## Kariyer araçları

### Kopya kağıdı: kümeleme kontrol listesi

- [ ] Değişkenler aynı ölçekte mi? (Standartlaştırma)
- [ ] Çok çarpık değişkenler dönüştürüldü mü? (log)
- [ ] Aykırı değerler kümeleri bozuyor mu?
- [ ] k nasıl seçildi? (Dirsek, siluet, **iş ihtiyacı**)
- [ ] Sonuç farklı başlangıçlarla tekrarlanabiliyor mu? (`random_state`, `n_init`)
- [ ] Her küme iş diliyle açıklanabiliyor mu?
- [ ] Küme büyüklükleri dengeli mi? Çok küçük küme bir aykırı değer grubu olabilir.

??? question "Mülakat soruları"

    ??? question "k-ortalamalarda k'yı nasıl seçersiniz?"
        Dirsek yöntemi (inertia'nın azalma hızının düştüğü nokta) ve siluet katsayısı gibi istatistiksel göstergelere bakarım. Ama son karar iş ihtiyacına göre verilir. Pazarlama ekibi 10 farklı kampanya yürütemiyorsa 4–5 segment daha kullanışlıdır.

    ??? question "k-ortalamalar hangi durumlarda iyi çalışmaz?"
        Kümeler küresel değilse (uzun, iç içe biçimler), boyutları ve yoğunlukları çok farklıysa ya da çok sayıda aykırı değer varsa. Bu durumlarda DBSCAN, Gauss karışım modelleri veya hiyerarşik kümeleme daha uygun olabilir. Kategorik veriler için k-modes kullanılır.

    ??? question "Birliktelik kurallarında destek, güven ve kaldıraç ne anlatır?"
        *Destek:* Ürün çiftinin tüm sepetlerdeki oranı. *Güven:* A alanların yüzde kaçının B'yi de aldığı. *Kaldıraç (lift):* Bu güvenin, B'nin genel satın alınma oranına bölümü. Lift 1'den büyükse ürünler beklenenden daha sık birlikte alınıyordur. Lift'e bakmadan yalnızca güvene bakmak, zaten çok satan ürünleri yanıltıcı biçimde öne çıkarır.

??? note "Sertifika ve eğitim"

    - **KNIME L1–L4 sertifikaları** (KNIME'ın ücretsiz kursları ve sınavları).
    - **scikit-learn MOOC** (Inria, ücretsiz): <https://inria.github.io/scikit-learn-mooc/>

??? note "Portfolyo projesi önerisi"

    > **"Müşteri Segmentasyonu Vaka Çalışması":** UCI Online Retail II verisiyle RFM + k-ortalamalar uygulayın. Segmentleri adlandırın, her biri için bir kampanya önerin ve sonucu tek sayfalık bir pazarlama sunumuna dönüştürün. Aynı akışı KNIME'da kurup ekran görüntüsünü README'ye ekleyin.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (9)"

    **Akademik ve ders kitapları**

    - Han, J., Pei, J. ve Tong, H. (2022). *Data Mining: Concepts and Techniques* (4. baskı). Morgan Kaufmann.
    - Witten, I. H., Frank, E., Hall, M. A. ve Pal, C. J. (2016). *Data Mining: Practical Machine Learning Tools and Techniques* (4. baskı). Morgan Kaufmann.
    - James, G., Witten, D., Hastie, T., Tibshirani, R. ve Taylor, J. (2023). *An Introduction to Statistical Learning with Applications in Python*. Springer. Ücretsiz: <https://www.statlearning.com/> (12. bölüm: denetimsiz öğrenme)
    - Chen, D. (2019). *Online Retail II* [Veri seti]. UCI Machine Learning Repository. <https://archive.ics.uci.edu/dataset/502/online+retail+ii>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - scikit-learn. *Clustering* kullanıcı kılavuzu. <https://scikit-learn.org/stable/modules/clustering.html>
    - R Core Team. *kmeans* belgesi. <https://stat.ethz.ch/R-manual/R-devel/library/stats/html/kmeans.html>
    - KNIME. *k-Means node* ve başlangıç kılavuzları. <https://docs.knime.com>
    - mlxtend. *Association rules*. <https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/association_rules/>

    **Uygulayıcı deneyimi**

    - Shmueli, G., Bruce, P. C., Gedeck, P. ve Patel, N. R. (2019). *Data Mining for Business Analytics: Concepts, Techniques and Applications in Python*. Wiley.
