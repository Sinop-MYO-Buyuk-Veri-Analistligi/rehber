---
title: BVA104 Makine Öğrenmesinin Temelleri
description: Denetimli öğrenme, eğitim-test ayrımı, aşırı öğrenme ve başarı ölçütleri; müşteri kaybı tahmini Python, R ve KNIME ile.
---

# BVA104 · Makine Öğrenmesinin Temelleri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">2. yarıyıl · Zorunlu</span><span>4 AKTS</span><span>Python (scikit-learn) · R · KNIME</span></div>

- Model örneklerden öğrenir ve hiç görmediği veriyle ölçülür.
- **Uygulama:** müşteri kaybı tahmini Python, R ve KNIME ile.
- Aşırı öğrenme, veri sızıntısı ve doğru başarı ölçütleri.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ3, PÇ4, PÇ5, PÇ11, PÇ12, PÇ15</p>
</div>

## Ders neyi öğretir?

**Makine öğrenmesi**, kuralları elle yazmak yerine **örneklerden öğrenen** programlar geliştirmektir. Klasik programlamada "kural + veri → sonuç" vardır. Makine öğrenmesinde ise "veri + sonuç → kural (model)" elde edilir.

??? info "Devamını oku"

    | Öğrenme türü | Elimizde ne var? | Örnek |
    |---|---|---|
    | **Denetimli** (supervised) | Girdi + doğru yanıt (etiket) | Bu müşteri ayrıldı mı? (sınıflandırma) · Gelecek ayın satışı? (regresyon) |
    | **Denetimsiz** (unsupervised) | Yalnızca girdi | Müşteri segmentleri ([BVA102](bva102-veri-madenciligi.md)) |
    | **Pekiştirmeli** (reinforcement) | Eylem + ödül/ceza | Oyun oynayan ajan, robot kontrolü |

??? info "Altın kurallar"

    1. **Modeli hiç görmediği veriyle değerlendirin.** Veri eğitim ve test kümelerine ayrılır. Test kümesi sınav kâğıdıdır ve modeli eğitirken asla kullanılmaz.
    2. **Aşırı öğrenme (overfitting) en büyük düşmandır.** Eğitim verisini ezberleyen model yeni veride başarısız olur. Basit model, karmaşık modelden çoğu zaman daha iyi genellenir.
    3. **Veri sızıntısına (data leakage) dikkat edin.** Tahmin anında bilinemeyecek bilgiyi modele vermek, testte harika ama gerçekte işe yaramaz sonuç verir. [Ortak veri setinde](../../baslarken/ortak-veri-seti.md) özellikler 2025 sonuna kadar, kayıp etiketi ise 2026'nın ilk çeyreğinden hesaplanarak bu sorun önlendi.
    4. **Tek bir ölçüt yetmez.** Dengesiz sınıflarda doğruluk (accuracy) yanıltıcıdır. Kesinlik, duyarlılık ve ROC AUC birlikte okunmalıdır.

??? info "Karışıklık matrisi ve ölçütler"

    | | Tahmin: Kalacak (0) | Tahmin: Kaybedilecek (1) |
    |---|---|---|
    | **Gerçek: Kaldı (0)** | Doğru negatif (DN) | Yanlış pozitif (YP) — boşuna indirim verildi |
    | **Gerçek: Ayrıldı (1)** | Yanlış negatif (YN) — müşteri kaçırıldı | Doğru pozitif (DP) |

    - **Kesinlik** = DP / (DP + YP): "Kaybedilecek" dediklerimizin yüzde kaçı gerçekten ayrıldı?
    - **Duyarlılık** = DP / (DP + YN): Ayrılan müşterilerin yüzde kaçını yakaladık?
    - **F1:** Kesinlik ve duyarlılığın uyumlu (harmonik) ortalaması.
    - **ROC AUC:** Rastgele seçilen bir kayıp müşteriye, kalan bir müşteriden daha yüksek risk puanı verme olasılığı (0,5 = yazı-tura, 1 = mükemmel).

## Sektörde nerede kullanılır?

??? example "Sektörlerden 7 örnek"

    | Sektör | Uygulama | Model türü |
    |---|---|---|
    | Telekom / abonelik | Abone kaybı tahmini | Sınıflandırma |
    | Bankacılık | Kredi skorlama, dolandırıcılık tespiti | Sınıflandırma (açıklanabilirlik zorunlu) |
    | E-ticaret | Ürün önerisi, talep tahmini | Öneri sistemleri, regresyon |
    | Sigorta | Hasar maliyeti tahmini | Regresyon |
    | Üretim | Kestirimci bakım | Sınıflandırma / anomali |
    | Sağlık | Hastaneye yeniden yatış riski | Sınıflandırma |
    | Kamu | Vergi denetimi için risk önceliklendirme | Sınıflandırma |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Özellik / hedef değişken | Feature / target (label) | Girdi / tahmin edilen değer |
    | Eğitim / test kümesi | Training / test set | Öğrenme / sınama verisi |
    | Doğrulama kümesi | Validation set | Ayar seçimi için ayrılan veri |
    | Çapraz doğrulama | Cross-validation | Veriyi k parçaya bölüp dönüşümlü test |
    | Aşırı / yetersiz öğrenme | Overfitting / underfitting | Ezberleme / öğrenememe |
    | Hiperparametre | Hyperparameter | Eğitimden önce seçilen ayar (ağaç derinliği gibi) |
    | Düzenlileştirme | Regularization | Aşırı öğrenmeyi önleyen ceza |
    | Karışıklık matrisi | Confusion matrix | Doğru/yanlış tahmin tablosu |
    | Kesinlik / duyarlılık | Precision / recall | Bkz. yukarıdaki açıklama |
    | Eşik değeri | Threshold | Olasılığı sınıfa çeviren sınır (varsayılan 0,5) |
    | Sınıf dengesizliği | Class imbalance | Bir sınıfın çok az olması |
    | Açıklanabilirlik | Explainability (XAI) | Modelin kararını açıklayabilme |

## Uygulama: aynı problem, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva104_kayip_tahmini.ipynb) Python örneğini tarayıcıda çalıştırın: [`kayip_tahmini`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva104_kayip_tahmini.ipynb)

:material-account-group: **Kulüpte uygula:** Bu konu [Özverili Yapay Zekâ Kulübü](https://ozverili-yapay-zeka-kulubu.github.io/) atölyesinde adım adım çalışılıyor: [İlk makine öğrenmesi modeli](https://ozverili-yapay-zeka-kulubu.github.io/atolyeler/02-ilk-makine-ogrenmesi-modeli/)

!!! question "Problem"
    `musteri_kayip.csv`: 2025'in ikinci yarısında aktif 970 müşteri ve 2026'nın ilk çeyreğinde alışveriş yapıp yapmadıkları (kayıp = 1). Kayıp oranı %38,6 (374 müşteri).

    1. Müşterileri **%70 eğitim / %30 test** olarak ayırın. Üç aracın aynı müşterilerle çalışması için bölümleme `ornekler/bva104/egitim_test_bolumu.csv` dosyasında sabitlendi.
    2. **Lojistik regresyon** ile kayıp olasılığını tahmin edin.
    3. Test kümesinde doğruluk, kesinlik, duyarlılık, F1 ve ROC AUC hesaplayın.
    4. Hangi değişkenlerin kaybı artırdığını yorumlayın.

=== "Python (scikit-learn)"

    ```python
    --8<-- "ornekler/bva104/python/kayip_tahmini.py"
    ```

=== "R"

    ```r
    --8<-- "ornekler/bva104/r/kayip_tahmini.R"
    ```

=== "KNIME"

    ```mermaid
    flowchart LR
        A[CSV Reader<br/>musteri_kayip.csv] --> C[Joiner<br/>musteri_id]
        B[CSV Reader<br/>egitim_test_bolumu.csv] --> C
        C --> D[Rule Engine<br/>premium, kadin 0/1]
        D --> E[Row Splitter<br/>bolum = egitim]
        E -- eğitim --> F[Logistic Regression Learner<br/>hedef: kayip]
        E -- test --> G[Logistic Regression Predictor]
        F --> G
        G --> H[Scorer<br/>karışıklık matrisi]
        G --> I[ROC Curve]
    ```

    1. İki **CSV Reader** ile veri ve bölümleme dosyasını okuyun, **Joiner** ile `musteri_id` üzerinden birleştirin.
    2. **Number To String** düğümüyle `kayip` sütununu metne çevirin (KNIME sınıflandırma hedefini kategorik ister).
    3. **Rule Engine** ile `premium` (`$uyelik$ = "Premium" => 1`, `TRUE => 0`) ve `kadin` sütunlarını oluşturun.
    4. **Row Splitter** (*Row Filter* ailesinden) ile `bolum = egitim` satırlarını bir çıkışa, `test` satırlarını diğerine ayırın.
    5. **Logistic Regression Learner**: hedef `kayip`, özellikler Python örneğindeki 11 değişken. *Reference category* olarak `0`'ı seçin.
    6. **Logistic Regression Predictor** ile test satırlarını puanlayın, *Append columns with predicted probabilities* seçeneğini açın.
    7. **Scorer** düğümü karışıklık matrisini ve doğruluğu, **ROC Curve** düğümü AUC değerini verir. Sonuçlar Python ve R ile aynı olmalıdır.

**Sonuç** (Python ve R birebir aynı karışıklık matrisini verdi)

| Model | Doğruluk | Kesinlik | Duyarlılık | F1 | ROC AUC |
|---|---:|---:|---:|---:|---:|
| Lojistik regresyon (Python, R) | 0,735 | 0,746 | 0,473 | 0,579 | 0,748 |
| Karar ağacı, derinlik 4 (Python) | 0,674 | 0,591 | 0,491 | 0,537 | 0,677 |

Lojistik regresyon karışıklık matrisi: **DN = 161, YP = 18, YN = 59, DP = 53**.

!!! success "İş diline çeviri"
    - Model, kaybedilecek dediği müşterilerin **%75'inde haklı** (kesinlik). Bu müşterilere gönderilecek kampanya büyük ölçüde doğru kişilere ulaşır.
    - Ancak ayrılan müşterilerin yalnızca **%47'sini yakalıyor** (duyarlılık). Kaçırılan müşteri maliyeti yüksekse **eşik 0,5'ten 0,4'e** düşürülebilir. Bu durumda daha fazla müşteri yakalanır, ama boşuna kampanya alanlar da artar. Doğru eşik, kampanya maliyeti ile kaybedilen müşterinin değeri karşılaştırılarak seçilir.
    - **Son siparişten bu yana geçen gün** en güçlü belirleyicidir (R: p < 0,001; karar ağacında önem 0,44). Premium üyelik ve sipariş sayısı ise kayıp riskini azaltıyor.
    - Basit lojistik regresyon, karar ağacından daha iyi sonuç verdi. Karmaşık model her zaman daha iyi değildir.

??? tip "Kendiniz deneyin"
    1. Eşiği 0,3–0,7 arasında değiştirip kesinlik-duyarlılık ödünleşimini tablo hâlinde gösterin.
    2. 5 katlı çapraz doğrulama ile ROC AUC'nin ortalamasını ve standart sapmasını hesaplayın (`cross_val_score`).
    3. `RandomForestClassifier` ve `HistGradientBoostingClassifier` deneyin. Lojistik regresyonu geçebiliyorlar mı?
    4. Bu modelin özelliklerini kendiniz üretmek için [BVA207 Özellik Mühendisliği](../3-yariyil/bva207-ozellik-muhendisligi.md) sayfasına geçin.

??? info "Neden bu üç araç?"

    - **Python (scikit-learn):** Klasik makine öğrenmesinde dünyanın en yaygın kütüphanesi. Tutarlı `fit / predict` arayüzü, iş hayatında doğrudan kullanılır.
    - **R:** İstatistiksel modelleme ve çıkarımda (katsayıların anlamlılığı, güven aralıkları) güçlüdür. Bankacılık risk ekiplerinde ve akademide yaygındır. Modern modelleme çerçevesi **tidymodels**'dir.
    - **KNIME:** Kod yazmadan makine öğrenmesi iş akışı kurmayı sağlar. Kurumsal ortamlarda iş birimleri ve analistler arasında ortak dil işlevi görür.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Tablo verisinde gradyan artırma hâlâ lider:** XGBoost, LightGBM ve CatBoost gibi yöntemler tablo verisinde çoğu zaman derin öğrenmeden daha iyi sonuç veriyor (Grinsztajn ve diğ., 2022). Tablo verisi için önceden eğitilmiş "temel modeller" (ör. TabPFN) ise yükselen bir araştırma alanı.
    - **AutoML ve yapay zekâ asistanları:** Model seçimi ve ayarlama giderek otomatikleşiyor. Analistin değeri, **problemi doğru kurmak, sızıntıyı önlemek ve sonucu yorumlamakta** yoğunlaşıyor.
    - **Açıklanabilirlik ve düzenleme:** Kredi ve işe alım gibi alanlarda modeller AB Yapay Zekâ Yasası kapsamında "yüksek riskli" sayılıyor. Bu alanlarda SHAP gibi açıklama yöntemleri ve **model kartları** (Mitchell ve diğ., 2019) standart hâle geliyor.
    - **MLOps:** Modeller artık "bir kez eğitilip bırakılmıyor". Veri değiştikçe performans izleniyor ve gerektiğinde model yeniden eğitiliyor (MLflow, model kayıt sistemleri).

## Kariyer araçları

### Kopya kağıdı: scikit-learn ile bir modelin yaşam döngüsü

```python
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X_e, X_t, y_e, y_t = train_test_split(X, y, test_size=0.3, stratify=y, random_state=42)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
print(cross_val_score(model, X_e, y_e, cv=5, scoring="roc_auc").mean())  # yalnızca eğitimde
model.fit(X_e, y_e)
olasilik = model.predict_proba(X_t)[:, 1]                                 # test bir kez kullanılır
```

| Durum | Ne yapmalı? |
|---|---|
| Eğitim başarısı yüksek, test düşük | Aşırı öğrenme: modeli sadeleştirin, düzenlileştirme, daha çok veri |
| İkisi de düşük | Yetersiz öğrenme: yeni özellikler, daha esnek model |
| Sınıflar çok dengesiz | `class_weight="balanced"`, eşik ayarı, PR eğrisi |
| Test sonucu "çok iyi" | Önce veri sızıntısından şüphelenin |

??? question "Mülakat soruları"

    ??? question "Doğruluk %95 çıktı, model iyi mi?"
        Sınıf dağılımına bakmadan bilemem. Dolandırıcılık oranı %5 ise "hiçbiri dolandırıcılık değil" diyen model de %95 doğruluk alır. Kesinlik, duyarlılık, PR AUC ve karışıklık matrisine bakarım.

    ??? question "Veri sızıntısına bir örnek verin."
        Kayıp tahmininde "müşterinin üyelik iptal tarihi" sütununu kullanmak. Bu bilgi, tahmin yapmak istediğimiz anda henüz mevcut değildir. Başka bir örnek, ölçekleme veya eksik değer doldurmayı tüm veriye uygulayıp sonra eğitim-test ayırmaktır. Doğrusu, bu işlemleri yalnızca eğitim verisinden öğrenip testi bunlarla dönüştürmektir (scikit-learn `Pipeline`).

    ??? question "Lojistik regresyon ile karar ağacı arasında nasıl seçim yaparsınız?"
        Lojistik regresyon yorumlanabilir katsayılar verir, az veriyle iyi çalışır ve doğrusal ilişkilerde güçlüdür. Karar ağacı doğrusal olmayan ilişkileri ve etkileşimleri yakalar, iş birimine kural olarak anlatılabilir, ama tek başına kararsızdır (küçük veri değişikliğinde yapısı değişir). Pratikte ikisini de çapraz doğrulamayla karşılaştırırım. Yorumlanabilirlik gerekiyorsa basit modeli tercih ederim.

??? note "Sertifika ve ücretsiz eğitim"

    - **Google Machine Learning Crash Course** (ücretsiz, 2024'te güncellendi): <https://developers.google.com/machine-learning/crash-course>
    - **scikit-learn MOOC** (Inria): <https://inria.github.io/scikit-learn-mooc/>
    - **Kaggle Learn — Intro to Machine Learning** ve Kaggle yarışmaları.
    - Bulut sertifikaları için: [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"Kayıp Tahmini ve Kampanya Maliyet Analizi":** Bu modeli genişletin. Her müşteri için kayıp olasılığını hesaplayın ve kampanya maliyeti (ör. 50 TL) ile müşterinin yıllık değerini kullanarak **kâr eğrisini** çizin. Hangi eşikte kâr en yüksek? Sonucu bir yönetici sunumuna dönüştürün.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (12)"

    **Akademik ve ders kitapları**

    - James, G., Witten, D., Hastie, T., Tibshirani, R. ve Taylor, J. (2023). *An Introduction to Statistical Learning with Applications in Python*. Springer. Ücretsiz: <https://www.statlearning.com/>
    - Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3. baskı). O'Reilly.
    - Kuhn, M. ve Silge, J. (2022). *Tidy Modeling with R*. O'Reilly. Ücretsiz: <https://www.tmwr.org/>
    - Molnar, C. (2022). *Interpretable Machine Learning* (2. baskı). Ücretsiz: <https://christophm.github.io/interpretable-ml-book/>
    - Lundberg, S. M. ve Lee, S.-I. (2017). A Unified Approach to Interpreting Model Predictions. *NeurIPS 30*. <https://arxiv.org/abs/1705.07874>
    - Mitchell, M. ve diğ. (2019). Model Cards for Model Reporting. *FAT\* '19*. <https://doi.org/10.1145/3287560.3287596>
    - Grinsztajn, L., Oyallon, E. ve Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? *NeurIPS 35 Datasets and Benchmarks*. <https://arxiv.org/abs/2207.08815>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - scikit-learn. *Supervised learning* ve *Model evaluation*. <https://scikit-learn.org/stable/supervised_learning.html>
    - KNIME. *Machine Learning* başlangıç kılavuzları. <https://www.knime.com/learning>
    - Google for Developers. *Machine Learning Crash Course*. <https://developers.google.com/machine-learning/crash-course>

    **Uygulayıcı deneyimi**

    - Burkov, A. (2019). *The Hundred-Page Machine Learning Book*. Ücretsiz okunabilir: <https://themlbook.com/>
    - Huyen, C. (2022). *Designing Machine Learning Systems*. O'Reilly.
