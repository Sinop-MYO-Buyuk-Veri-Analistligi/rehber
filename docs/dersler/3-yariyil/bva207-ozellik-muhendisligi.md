---
title: BVA207 Özellik Mühendisliği
description: Ham işlem verisinden anlamlı özellikler üretmek, dönüştürmek ve seçmek; aynı özellik seti Python, SQL ve R ile üretiliyor ve modele katkısı ölçülüyor.
---

# BVA207 · Özellik Mühendisliği

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Zorunlu</span><span>3 AKTS</span><span>Python (pandas, scikit-learn) · SQL · R (dplyr)</span></div>

- Başarının kaynağı çoğu zaman algoritma değil, verinin modele sunuluşudur.
- **Uygulama:** ham işlemlerden müşteri özellikleri Python, SQL ve R ile.
- Sızıntıdan kaçın, her özelliğin katkısını ölç.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ3, PÇ4, PÇ12, PÇ13, PÇ14</p>
</div>

## Ders neyi öğretir?

**Özellik** (*feature*), modele verilen her girdi değişkenidir. **Özellik mühendisliği**, alan bilgisini kullanarak ham veriden modelin öğrenmesini kolaylaştıran değişkenler üretme sürecidir (Kuhn ve Johnson, 2019; Zheng ve Casari, 2018).

??? info "Özellik mühendisliğinin dört işi"

    | İş | Ne yapılır? | Örnek |
    |---|---|---|
    | **Üretme** (creation) | Ham kayıtlardan yeni bilgi çıkarmak | Siparişlerden "son 90 günde sipariş sayısı" |
    | **Dönüştürme** (transformation) | Dağılımı ve ölçeği düzenlemek | Çarpık harcamaya `log(1+x)`, standartlaştırma |
    | **Kodlama** (encoding) | Kategorik veriyi sayıya çevirmek | Tek sıcak kodlama (*one-hot*), hedef kodlama |
    | **Seçme** (selection) | Gereksiz/gürültülü özellikleri çıkarmak | Önem puanları, düzenlileştirme |

??? info "Davranış verisinden özellik üretme kalıpları"

    - **Yakınlık–sıklık–parasal değer (RFM):** Son ne zaman, ne sıklıkla, ne kadar?
    - **Zaman pencereleri:** Son 30/90/365 gündeki toplamlar.
    - **Eğilim (trend):** Son dönem ile önceki dönemin oranı. 1'den büyükse müşteri hızlanıyor demektir.
    - **Oranlar ve paylar:** İade oranı, mobil oranı, kampanya dönemi payı.
    - **Çeşitlilik:** Kaç farklı kategoriden alışveriş yapıldı?
    - **Aralıklar:** Siparişler arası ortalama gün.

    !!! danger "Altın kural: geleceği kullanmayın (veri sızıntısı)"
        Her özellik, **tahmin anında gerçekten bilinebilecek** bilgiyle hesaplanmalıdır. Bu örnekte analiz tarihi 2025-12-31'dir. Bu tarihten sonraki hiçbir sipariş özellik hesabına girmez; kayıp etiketi ise 2026'nın ilk çeyreğinden gelir. Ölçekleme ve doldurma gibi dönüşümler de yalnızca eğitim verisinden öğrenilmelidir (scikit-learn `Pipeline`).

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Model | Kritik özellikler |
    |---|---|---|
    | Bankacılık | Kredi skoru | Gelir/borç oranı, son 6 ay gecikme sayısı, limit kullanım oranı |
    | Telekom | Abone kaybı | Son 30 gün kullanım düşüşü, şikâyet sayısı, sözleşme bitimine kalan gün |
    | E-ticaret | Öneri ve kayıp | RFM, kategori tercihleri, sepet terk oranı |
    | Sigorta | Hasar tahmini | Araç yaşı, bölge risk endeksi, geçmiş hasar sıklığı |
    | Üretim | Arıza tahmini | Sensör değerlerinin hareketli ortalaması ve değişim hızı |
    | Dolandırıcılık | İşlem riski | Son 1 saatteki işlem sayısı, alışılmadık konum, tutarın kişisel ortalamadan sapması |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (11 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Özellik | Feature | Modele giren değişken |
    | Toplulaştırma | Aggregation | Çok satırı tek değere indirme (toplam, ortalama) |
    | Zaman penceresi | Time window | Belirli bir dönemle sınırlı hesap |
    | Tek sıcak kodlama | One-hot encoding | Her kategori için 0/1 sütunu |
    | Hedef kodlama | Target encoding | Kategoriyi hedefin ortalamasıyla temsil etme (sızıntı riski!) |
    | Standartlaştırma / normalleştirme | Standardization / normalization | Ölçeği eşitleme |
    | Log dönüşümü | Log transform | Çarpıklığı azaltma |
    | Etkileşim özelliği | Interaction feature | İki değişkenin çarpımı ya da birleşimi |
    | Özellik seçimi | Feature selection | Yararlı özellikleri seçme |
    | Özellik deposu | Feature store | Özellikleri tek tanımla saklayıp paylaşma sistemi |
    | Analiz (kesim) tarihi | Cut-off date | Özelliklerin hesaplandığı son an |

## Uygulama: aynı özellikler, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva207_ozellik_muhendisligi.ipynb) Python örneğini tarayıcıda çalıştırın: [`ozellik_muhendisligi`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva207_ozellik_muhendisligi.ipynb)

!!! question "Problem"
    [BVA104](../2-yariyil/bva104-makine-ogrenmesinin-temelleri.md)'teki kayıp modelini **ham verilerden başlayarak** kurun:

    1. 2025-12-31 kesim tarihiyle her müşteri için **RFM** ve şu **7 davranış özelliğini** üretin: son 90 günde sipariş ve harcama, sipariş eğilimi (son 90 gün / önceki 90 gün), kategori çeşitliliği, ortalama indirim, Kasım (kampanya) payı ve siparişler arası ortalama gün.
    2. Aynı özellikleri **Python, SQL ve R** ile üretip sonuçların eşleştiğini doğrulayın.
    3. Modeli üç aşamada karşılaştırın: (A) yalnızca müşteri tablosundaki ham bilgiler, (B) + RFM, (C) + davranış özellikleri.

=== "Python (pandas + scikit-learn)"

    ```python
    --8<-- "ornekler/bva207/python/ozellik_muhendisligi.py"
    ```

=== "SQL"

    Özellikleri veritabanının içinde, veriyi taşımadan üretmek sektörde yaygındır (dbt, veri ambarı). Bu dosya DuckDB ile çalışır. PostgreSQL ve diğer veritabanlarına küçük değişikliklerle uyarlanabilir.

    ```sql
    --8<-- "ornekler/bva207/sql/ozellikler.sql"
    ```

=== "R (dplyr)"

    ```r
    --8<-- "ornekler/bva207/r/ozellik_muhendisligi.R"
    ```

**Sonuçlar**

- Üç araçla üretilen özellikler 1.567 müşteri için **eşleşti**. Yalnızca yuvarlama kuralı farkı olabilir: pandas yarımları çifte yuvarlar, SQL yukarı yuvarlar.
- Modelin test kümesindeki başarısı (lojistik regresyon, ROC AUC):

| Aşama | Özellikler | ROC AUC |
|---|---|---:|
| A | Yalnızca ham müşteri bilgisi (yaş, cinsiyet, üyelik, kayıt süresi) | 0,542 |
| B | A + **RFM** (yakınlık, sıklık, log harcama) | **0,754** |
| C | B + 7 davranış özelliği | 0,742 |

!!! success "Bu tablonun öğrettikleri"
    1. **Ham veri modele neredeyse hiçbir şey öğretmiyor** (AUC 0,54, yazı-turadan biraz iyi). Değer, işlem kayıtlarından türetilen özelliklerde.
    2. **Üç basit RFM özelliği** başarıyı 0,54'ten 0,75'e çıkardı. İyi seçilmiş az sayıda özellik, karmaşık algoritmalardan daha çok fark yaratır.
    3. **Daha fazla özellik her zaman daha iyi değildir.** Yeni davranış özellikleri RFM'nin zaten taşıdığı bilgiyi tekrarladığı için modele katkı yapmadı, hatta küçük bir düşüş oldu. Her yeni özellik **doğrulama verisiyle sınanmalı**, katkı yapmıyorsa çıkarılmalıdır.

??? tip "Kendiniz deneyin"
    1. C aşamasını **rastgele orman** ile tekrarlayın. Ağaç tabanlı modeller etkileşimleri kendileri yakaladığı için sonuç değişiyor mu?
    2. `siparis_egilimi` özelliğini önceki 90 gün yerine **önceki yılın aynı dönemiyle** hesaplayın.
    3. Bilerek bir **sızıntı** yaratın: 2026 Ocak siparişlerini özelliklere ekleyin. AUC'ye ne oluyor? Bu sonuç neden gerçekte kullanılamaz?
    4. Kategoriler için tek sıcak kodlama yapın (her kategoriden harcama payı) ve katkısını ölçün.

??? info "Neden bu üç araç?"

    - **Python (pandas, scikit-learn):** Özellik üretme, dönüştürme ve model doğrulamayı aynı akışta birleştirir. `Pipeline` ve `ColumnTransformer` sızıntıyı önleyen standart yapılardır.
    - **SQL:** Şirket verisi çoğunlukla veritabanında durur. Özellikleri veriyi taşımadan, veritabanının gücüyle üretmek hem hızlı hem de güvenlidir. **dbt** gibi araçlarla SQL özellik tanımları sürüm kontrolüne alınır.
    - **R (dplyr / tidymodels):** Okunaklı dönüşüm dili. `recipes` paketi aynı işi "tarif" mantığıyla, sızıntısız biçimde yapar.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Özellik depoları (feature stores):** Feast, Databricks Feature Store, Vertex AI Feature Store gibi sistemler özelliklerin bir kez tanımlanıp hem eğitimde hem canlı tahminde **aynı biçimde** hesaplanmasını sağlıyor. Bu, eğitim-canlı ortam tutarsızlığını önlüyor.
    - **Gömmeler özellik olarak:** Metin, ürün ve kullanıcı gömmeleri (embeddings) tablo modellerine özellik olarak ekleniyor ([BVA110](../2-yariyil/bva110-dogal-dil-isleme.md)).
    - **Yapay zekâ destekli özellik keşfi:** Dil modelleri veri sözlüğünden aday özellik fikirleri ve kodları üretebiliyor. Ancak sızıntı kontrolü ve doğrulama insan sorumluluğunda kalıyor.
    - **Otomatik özellik üretimi:** Featuretools gibi kütüphaneler ilişkisel tablolardan binlerce aday özellik üretebiliyor. Bu durum, özellik seçimini ve doğrulamayı daha da önemli kılıyor.

## Kariyer araçları

### Kopya kağıdı: özellik fikirleri listesi (müşteri verisi)

| Kategori | Özellik fikirleri |
|---|---|
| Zaman | Son işlemden geçen gün, ilk işlemden geçen gün, hafta sonu payı, gece işlemi payı |
| Sıklık | Son 7/30/90 gün işlem sayısı, işlemler arası ortalama ve standart sapma |
| Parasal | Toplam, ortalama, en yüksek sepet; son dönem / önceki dönem oranı |
| Çeşitlilik | Kategori, kanal, ödeme yöntemi sayısı |
| Kalite | İade oranı, şikâyet sayısı, ortalama kargo süresi |
| Etkileşim | Premium × harcama, yaş grubu × kanal |
| Dönüşüm | log(1+x), karekök, yüzdelik sıra (rank), kutulama (binning) |

??? question "Mülakat soruları"

    ??? question "Hedef kodlama (target encoding) neden sızıntı riski taşır, nasıl önlenir?"
        Bir kategoriyi hedefin ortalamasıyla temsil ederken aynı satırın kendi hedef değeri de hesaba girer. Model, cevabı özelliğin içinden "görmüş" olur. Önlemek için ortalamalar yalnızca eğitim verisinden, tercihen çapraz doğrulama katlarının dışından (*out-of-fold*) hesaplanır ve az gözlemli kategoriler genel ortalamaya doğru düzeltilir.

    ??? question "Ağaç tabanlı modellerde ölçekleme gerekir mi?"
        Genellikle hayır. Karar ağaçları eşik değerleriyle böldüğü için monoton dönüşümlerden etkilenmez. Lojistik regresyon, k-en yakın komşu ve sinir ağları gibi mesafe veya gradyan tabanlı modellerde ise ölçekleme önemlidir.

    ??? question "Bir özelliğin işe yarayıp yaramadığını nasıl anlarsınız?"
        Modeli özellik varken ve yokken aynı çapraz doğrulama düzeninde karşılaştırırım (ablation). Permütasyon önemi ve SHAP değerlerine bakarım. Özelliğin iş açısından mantıklı olup olmadığını ve canlı ortamda da hesaplanabilir olduğunu kontrol ederim.

??? note "Portfolyo projesi önerisi"

    > **"Özellik Mühendisliği Ablasyon Çalışması":** Kaggle'daki açık bir kayıp (churn) veri setinde 20 aday özellik üretin. Her birini tek tek ekleyip çıkararak (ablation) katkısını ölçün, sızıntı içeren özellikleri tespit edin ve sonuçları "hangi özellik neden işe yaradı" başlıklı bir raporla paylaşın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (10)"

    **Akademik ve ders kitapları**

    - Kuhn, M. ve Johnson, K. (2019). *Feature Engineering and Selection: A Practical Approach for Predictive Models*. CRC Press. Ücretsiz: <https://www.feat.engineering/>
    - Zheng, A. ve Casari, A. (2018). *Feature Engineering for Machine Learning*. O'Reilly.
    - Kapoor, S. ve Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns, 4*(9), 100804. <https://doi.org/10.1016/j.patter.2023.100804>
    - Kuhn, M. ve Silge, J. (2022). *Tidy Modeling with R* (8. bölüm: recipes). Ücretsiz: <https://www.tmwr.org/>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - scikit-learn. *Preprocessing data* ve *Pipelines and composite estimators*. <https://scikit-learn.org/stable/modules/preprocessing.html>
    - DuckDB. *SQL Introduction*. <https://duckdb.org/docs/stable/sql/introduction>
    - Feast. *Feature store belgeleri*. <https://docs.feast.dev/>
    - dbt Labs. *dbt belgeleri*. <https://docs.getdbt.com/>

    **Uygulayıcı deneyimi**

    - Ozdemir, S. (2022). *Feature Engineering Bookcamp*. Manning.
    - Huyen, C. (2022). *Designing Machine Learning Systems* (5. bölüm: özellik mühendisliği). O'Reilly.
