---
title: BVA213 Derin Öğrenmenin Temelleri
description: Yapay nöron, katmanlar, kayıp fonksiyonu, geri yayılım ve optimizasyon; aynı sinir ağı PyTorch, Keras/TensorFlow ve JAX ile.
---

# BVA213 · Derin Öğrenmenin Temelleri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>PyTorch · TensorFlow / Keras · JAX</span></div>

- Sinir ağı katman katman öğrenir: kayıp, geri yayılım, optimizasyon.
- **Uygulama:** el yazısı rakam tanıma PyTorch, Keras ve JAX ile.
- Mimari türleri ve güncel eğilimler.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ4, PÇ7, PÇ12</p>
</div>

## Ders neyi öğretir?

**Derin öğrenme**, çok katmanlı yapay sinir ağlarıyla veriden doğrudan temsil öğrenen makine öğrenmesi alanıdır (Goodfellow, Bengio ve Courville, 2016). "Derin" kelimesi katman sayısını anlatır.

??? info "Bir sinir ağı nasıl öğrenir? (Dört adım)"

    ```mermaid
    flowchart LR
        A["1. İleri geçiş<br/>girdi → katmanlar → tahmin"] --> B["2. Kayıp<br/>tahmin ne kadar yanlış?"]
        B --> C["3. Geri yayılım<br/>her ağırlığın hataya katkısı<br/>(zincir kuralı ile türev)"]
        C --> D["4. Güncelleme<br/>ağırlık ← ağırlık − öğrenme oranı × türev"]
        D --> A
    ```

    - **Nöron:** Girdilerin ağırlıklı toplamını alır, bir **aktivasyon fonksiyonundan** (ReLU, sigmoid) geçirir. Aktivasyon olmasaydı, katman sayısı ne olursa olsun ağ tek bir doğrusal model gibi davranırdı.
    - **Kayıp fonksiyonu:** Sınıflandırmada çapraz entropi, regresyonda ortalama kare hata.
    - **Geri yayılım:** [BVA109 Matematik](../1-yariyil/bva109-matematik.md)'te öğrendiğiniz türevin, zincir kuralıyla binlerce ağırlığa uygulanmasıdır. Modern kütüphaneler bunu **otomatik türev** ile yapar.
    - **Optimizasyon:** Gradyan inişi ve onun uyarlamalı sürümleri (Adam gibi). **Dönem (epoch)** tüm verinin bir kez işlenmesi, **yığın (batch)** her adımda kullanılan örnek grubudur.

??? info "Mimari ailesi"

    | Mimari | Veri türü | Temel fikir | Örnek kullanım |
    |---|---|---|---|
    | Çok katmanlı algılayıcı (MLP) | Tablo, düz vektör | Tam bağlı katmanlar | Bu sayfadaki örnek |
    | Evrişimli ağ (CNN) | Görüntü | Yerel desenleri (kenar, doku) paylaşılan filtrelerle öğrenme | Ürün fotoğrafı sınıflandırma, tıbbi görüntü |
    | Tekrarlayan ağ (RNN/LSTM) | Dizi, zaman serisi | Önceki adımın bilgisini taşıma | Eski nesil dil ve zaman serisi modelleri |
    | Transformer | Metin, görüntü, ses | Dikkat mekanizması ile tüm diziye aynı anda bakma | Büyük dil modelleri ([BVA118](../2-yariyil/bva118-uretken-yapay-zekalar.md)) |
    | Difüzyon modelleri | Görüntü üretimi | Gürültüden adım adım görüntü üretme | Metinden görsel üretme |

??? info "Aşırı öğrenmeye karşı"

    Sinir ağlarının çok sayıda parametresi vardır ve küçük veride kolayca ezber yaparlar. Başlıca önlemler: **doğrulama kümesi ve erken durdurma**, **bırakma (dropout)**, **ağırlık cezası** ve **veri artırma**. En etkili önlemlerden biri de **transfer öğrenmedir**: Büyük veriyle önceden eğitilmiş bir modeli kendi küçük verinize uyarlamak.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 7 örnek"

    | Sektör | Uygulama | Mimari |
    |---|---|---|
    | Perakende | Görsel arama ("bu ürüne benzeyenler"), raf görüntüsü analizi | CNN, görsel transformer |
    | Sağlık | Röntgen ve MR görüntülerinde bulgu tespiti | CNN |
    | Bankacılık | Belge okuma (OCR), dolandırıcılık tespiti | CNN + transformer, MLP |
    | Üretim | Görsel kalite kontrol, kestirimci bakım | CNN, zaman serisi modelleri |
    | Tarım | Uydu/drone görüntülerinden ürün sağlığı | CNN |
    | Otomotiv | Sürücü destek sistemleri | CNN, transformer |
    | Her sektör | Sohbet asistanları, belge özetleme | Transformer (LLM) |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (14 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Yapay nöron | Artificial neuron | Ağırlıklı toplam + aktivasyon |
    | Katman | Layer | Nöron grubu |
    | Aktivasyon fonksiyonu | Activation function | Doğrusal olmayanlık katar (ReLU, sigmoid, softmax) |
    | Ağırlık / sapma | Weight / bias | Öğrenilen parametreler |
    | Kayıp fonksiyonu | Loss function | Hatanın sayısal ölçüsü |
    | Geri yayılım | Backpropagation | Hatanın türevini katmanlar boyunca geri taşıma |
    | Otomatik türev | Automatic differentiation | Türevlerin kütüphanece hesaplanması |
    | Öğrenme oranı | Learning rate | Güncelleme adımının büyüklüğü |
    | Dönem / yığın | Epoch / batch | Verinin tamamı bir kez / bir adımdaki örnekler |
    | Bırakma | Dropout | Eğitimde rastgele nöronları kapatma |
    | Erken durdurma | Early stopping | Doğrulama hatası artınca eğitimi durdurma |
    | Transfer öğrenme | Transfer learning | Önceden eğitilmiş modeli uyarlama |
    | Tensör | Tensor | Çok boyutlu sayı dizisi |
    | GPU | Graphics Processing Unit | Paralel hesaplamayla eğitimi hızlandıran işlemci |

## Uygulama: aynı ağ, üç çerçeve

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva213_jax_rakam_tanima.ipynb) Python örneğini tarayıcıda çalıştırın: [`jax_rakam_tanima`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva213_jax_rakam_tanima.ipynb) · [`keras_rakam_tanima`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva213_keras_rakam_tanima.ipynb) · [`pytorch_rakam_tanima`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva213_pytorch_rakam_tanima.ipynb)

!!! question "Problem"
    scikit-learn ile gelen **1.797 el yazısı rakam** görüntüsünü (8×8 piksel, 0–9 arası rakamlar) sınıflandırın. Veri internet gerektirmez.

    - **Mimari:** 64 girdi → 64 nöronlu gizli katman (ReLU) → 10 çıktı. Toplam **4.810 parametre** vardır.
    - **Eğitim:** %80 eğitim / %20 test, 30 dönem, 32'lik yığın, çapraz entropi kaybı.
    - PyTorch ve Keras'ta **Adam** eniyileyicisi (öğrenme oranı 0,001) kullanılır. JAX'ta ise geri yayılımı açıkça göstermek için **sade gradyan inişi** (öğrenme oranı 0,1) elle yazıldı.

=== "PyTorch"

    ```python
    --8<-- "ornekler/bva213/pytorch/rakam_tanima.py"
    ```

=== "Keras / TensorFlow"

    ```python
    --8<-- "ornekler/bva213/keras/rakam_tanima.py"
    ```

=== "JAX"

    ```python
    --8<-- "ornekler/bva213/jax/rakam_tanima.py"
    ```

**Sonuçlar** (CPU'da, her biri birkaç saniyede eğitildi):

| Çerçeve | Parametre | Test doğruluğu |
|---|---:|---:|
| Keras 3 (TensorFlow arka ucu) | 4.810 | 0,969 |
| PyTorch | 4.810 | 0,964 |
| JAX (elle gradyan inişi) | 4.810 | 0,961 |

!!! info "Neden sonuçlar birebir aynı değil?"
    Üç çerçeve aynı mimariyi kullansa da ağırlıkların rastgele başlatılması, veri karıştırma sırası ve eniyileyici ayrıntıları farklıdır. Derin öğrenmede sonuçlar **tohum (seed)** değerine de duyarlıdır. Bu yüzden ciddi karşılaştırmalarda deney birkaç farklı tohumla tekrarlanır ve ortalama ± standart sapma raporlanır. Bu örnekte üç çerçeve de %96–97 doğruluğa ulaştı. Basit bir lojistik regresyon da bu veri setinde yüksek başarı verir. Derin öğrenmenin üstünlüğü görüntü, ses ve metin gibi **büyük ve yapılandırılmamış** verilerde ortaya çıkar.

??? tip "Kendiniz deneyin"
    1. Gizli katmanı 16 ve 256 nörona çıkarın. Eğitim ve test doğruluğu arasındaki fark (aşırı öğrenme) nasıl değişiyor?
    2. Keras modeline `layers.Dropout(0.3)` ekleyin ve `keras.callbacks.EarlyStopping` kullanın.
    3. Görüntüyü 8×8 matris olarak ele alan küçük bir **CNN** (`Conv2D` / `nn.Conv2d`) kurun.
    4. Aynı veride `sklearn.linear_model.LogisticRegression` modelini deneyin. Derin öğrenme burada ne kadar fark yaratıyor?

??? info "Neden bu üç çerçeve?"

    - **PyTorch:** Araştırmada ve giderek endüstride en yaygın derin öğrenme çerçevesi (Paszke ve diğ., 2019). Hugging Face modellerinin büyük çoğunluğu PyTorch ile kullanılır. 2022'den beri Linux Vakfı altındaki PyTorch Vakfı tarafından yönetilir.
    - **TensorFlow / Keras:** Google'ın çerçevesi. Üretim ortamı, mobil ve gömülü cihazlar (LiteRT, eski adıyla TensorFlow Lite) tarafında güçlü. **Keras 3** artık TensorFlow, PyTorch veya JAX'ı arka uç olarak kullanabiliyor ve yeni başlayanlar için en okunaklı API'dir.
    - **JAX:** NumPy benzeri yazım, otomatik türev ve derleme. Google DeepMind'ın araştırmalarında ve büyük modellerin eğitiminde kullanılıyor. Geri yayılımın "perde arkasını" anlamak için de eğiticidir.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Ölçek ve hesaplama:** Son on yılda büyük modellerin eğitiminde kullanılan hesaplama miktarı çok hızlı arttı (Sevilla ve diğ., 2022). Stanford Yapay Zekâ Endeksi 2026, model yeteneklerindeki hızlı ilerlemenin sürdüğünü ancak başarının alanlar arasında dengesiz olduğunu vurguluyor.
    - **Temel modeller ve ince ayar:** Sıfırdan model eğitmek yerine önceden eğitilmiş modelleri LoRA gibi parametre-verimli yöntemlerle uyarlamak standart hâle geldi.
    - **Küçük ve verimli modeller:** Niceleme (quantization) ve damıtma (distillation) ile modeller telefonda ve dizüstü bilgisayarda çalışabiliyor.
    - **Çok kipli modeller:** Metin, görüntü, ses ve videoyu birlikte işleyen modeller yaygınlaştı.
    - **Çerçeveler arası yakınlaşma:** Keras 3'ün çok arka uçlu yapısı ve PyTorch'un derleyicisi (`torch.compile`), çerçeve seçiminin önemini azaltıp kavramların önemini artırdı.

## Kariyer araçları

### Kopya kağıdı: aynı kavram üç çerçevede

| Kavram | PyTorch | Keras | JAX |
|---|---|---|---|
| Tam bağlı katman | `nn.Linear(64, 64)` | `layers.Dense(64)` | `x @ W + b` |
| Aktivasyon | `nn.ReLU()` | `activation="relu"` | `jax.nn.relu` |
| Kayıp | `nn.CrossEntropyLoss()` | `"sparse_categorical_crossentropy"` | `-mean(log_softmax(...)[y])` |
| Türev | `loss.backward()` | `model.fit` içinde otomatik | `jax.grad(kayip)` |
| Eniyileyici | `torch.optim.Adam` | `keras.optimizers.Adam` | elle veya `optax` |
| Tohum | `torch.manual_seed(42)` | `keras.utils.set_random_seed(42)` | `jax.random.PRNGKey(42)` |
| GPU'ya taşı | `model.to("cuda")` | otomatik | otomatik |

??? question "Mülakat soruları"

    ??? question "Aktivasyon fonksiyonu neden gereklidir?"
        Aktivasyon olmadan her katman doğrusal bir dönüşümdür. Doğrusal dönüşümlerin art arda uygulanması yine tek bir doğrusal dönüşüme eşittir. Yani ağ ne kadar derin olursa olsun doğrusal bir modelden fazlasını öğrenemez. ReLU gibi doğrusal olmayan fonksiyonlar karmaşık ilişkileri öğrenmeyi mümkün kılar.

    ??? question "Öğrenme oranı çok büyük ya da çok küçük seçilirse ne olur?"
        Çok büyükse güncellemeler en iyi noktanın üzerinden atlar ve kayıp salınır ya da patlar. Çok küçükse eğitim çok yavaş ilerler veya kötü bir noktada takılır. Pratikte öğrenme oranı taraması yapılır ve öğrenme oranı zamanlayıcıları kullanılır.

    ??? question "Elinizde 500 etiketli ürün fotoğrafı var. Nasıl sınıflandırıcı kurarsınız?"
        Sıfırdan eğitmem. ImageNet benzeri büyük veride önceden eğitilmiş bir modeli (ResNet, EfficientNet veya bir görsel transformer) alır, son katmanını kendi sınıflarıma göre değiştirip **transfer öğrenme** ile ince ayar yaparım. Veri artırma (döndürme, kırpma) kullanır ve doğrulama kümesiyle aşırı öğrenmeyi izlerim.

??? note "Ücretsiz eğitim"

    - **Dive into Deep Learning** (d2l.ai): PyTorch, JAX ve TensorFlow ile etkileşimli ücretsiz kitap.
    - **fast.ai — Practical Deep Learning for Coders** (ücretsiz kurs).
    - **PyTorch Tutorials** ve **Keras Code Examples**.
    - **Google Colab**: Ücretsiz GPU ile not defteri ortamı.

??? note "Portfolyo projesi önerisi"

    > **"Ürün Fotoğrafı Sınıflandırıcı":** Açık bir ürün görüntü veri setinde (ör. Fashion-MNIST) önce MLP, sonra CNN, en sonda önceden eğitilmiş bir modelle transfer öğrenme yapın. Üç yaklaşımın doğruluğunu, eğitim süresini ve parametre sayısını tabloyla karşılaştırın. Modeli basit bir web arayüzüyle (Gradio veya Streamlit) denenebilir hâle getirin.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (14)"

    **Akademik ve ders kitapları**

    - Goodfellow, I., Bengio, Y. ve Courville, A. (2016). *Deep Learning*. MIT Press. Ücretsiz: <https://www.deeplearningbook.org/>
    - Zhang, A., Lipton, Z. C., Li, M. ve Smola, A. J. (2023). *Dive into Deep Learning*. Cambridge University Press. Ücretsiz: <https://d2l.ai/>
    - Prince, S. J. D. (2023). *Understanding Deep Learning*. MIT Press. Ücretsiz: <https://udlbook.github.io/udlbook/>
    - He, K., Zhang, X., Ren, S. ve Sun, J. (2016). Deep Residual Learning for Image Recognition. *CVPR 2016*. <https://arxiv.org/abs/1512.03385>
    - Paszke, A. ve diğ. (2019). PyTorch: An Imperative Style, High-Performance Deep Learning Library. *NeurIPS 32*. <https://arxiv.org/abs/1912.01703>
    - Ruder, S. (2016). An overview of gradient descent optimization algorithms. arXiv:1609.04747. <https://arxiv.org/abs/1609.04747>
    - Sevilla, J. ve diğ. (2022). Compute Trends Across Three Eras of Machine Learning. *IJCNN 2022*. <https://arxiv.org/abs/2202.05924>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - PyTorch. *Tutorials*. <https://pytorch.org/tutorials/>
    - Keras. *Keras 3 belgeleri*. <https://keras.io/>
    - JAX. *JAX belgeleri*. <https://docs.jax.dev/>
    - Stanford HAI (2026). *AI Index Report 2026*. <https://hai.stanford.edu/ai-index>

    **Uygulayıcı deneyimi**

    - Chollet, F. (2021). *Deep Learning with Python* (2. baskı). Manning.
    - Raschka, S., Liu, Y. ve Mirjalili, V. (2022). *Machine Learning with PyTorch and Scikit-Learn*. Packt.
    - Howard, J. ve Gugger, S. (2020). *Deep Learning for Coders with fastai and PyTorch*. O'Reilly. Ücretsiz: <https://course.fast.ai/>
