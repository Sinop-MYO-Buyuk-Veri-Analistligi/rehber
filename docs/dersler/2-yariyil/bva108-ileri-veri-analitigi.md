---
title: BVA108 İleri Veri Analitiği
description: Betimleyici, tanılayıcı, tahmine dayalı ve yönlendirici analitik; zaman serisi tahmini Python, R ve Excel ile ve kıyas modeliyle değerlendirme.
---

# BVA108 · İleri Veri Analitiği

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">2. yarıyıl · Zorunlu</span><span>4 AKTS</span><span>Python (statsmodels) · R (forecast) · Excel (TAHMİN.ETS)</span></div>

- Analitiğin dört düzeyi: ne oldu, neden oldu, ne olacak, ne yapmalı?
- **Uygulama:** 2026 ilk çeyrek satış tahmini Python, R ve Excel ile.
- Her tahmini basit bir kıyas modeliyle karşılaştır.

<p class="pc">Program çıktılarına katkı: PÇ4, PÇ8, PÇ12, PÇ13, PÇ14, PÇ15, PÇ16 · ardından PÇ6</p>
</div>

## Ders neyi öğretir?

??? info "Analitiğin dört düzeyi"

    | Düzey | Soru | Örnek çıktı | Zorluk / değer |
    |---|---|---|---|
    | **Betimleyici** (descriptive) | Ne oldu? | Aylık satış raporu | Düşük |
    | **Tanılayıcı** (diagnostic) | Neden oldu? | Kasım artışının kampanya etkisi analizi | Orta |
    | **Tahmine dayalı** (predictive) | Ne olacak? | Gelecek çeyreğin satış tahmini | Yüksek |
    | **Yönlendirici** (prescriptive) | Ne yapmalıyız? | Stok ve fiyat optimizasyonu | En yüksek |

    Bu derste odak, işletmelerde en sık ihtiyaç duyulan tahmine dayalı analitik türü olan **zaman serisi tahminidir**.

??? info "Zaman serisinin bileşenleri"

    Bir satış serisi genellikle şu parçalara ayrılır:

    - **Düzey** (level): Serinin o anki ortalama seviyesi.
    - **Eğilim** (trend): Uzun dönemli artış veya azalış.
    - **Mevsimsellik** (seasonality): Belirli aralıklarla tekrarlanan örüntü (ör. her kasımda artış).
    - **Düzensiz bileşen** (noise): Açıklanamayan rastgele dalgalanma.

    **Üstel düzeltme (exponential smoothing / ETS)** yöntemi, bu bileşenleri yakın geçmişe daha fazla ağırlık vererek günceller. Holt-Winters adıyla da bilinir ve iş dünyasında en çok kullanılan tahmin ailesidir (Hyndman ve Athanasopoulos, 2021).

    !!! warning "Tahminin altın kuralları"
        1. **Gelecekteki veriyi saklayın:** Modeli geçmişle eğitip hiç görmediği dönemde sınayın.
        2. **Her zaman basit bir kıyas modeliyle karşılaştırın:** "Geçen yılın aynı ayı" gibi naif bir tahmin, karmaşık modeli çoğu zaman yener.
        3. **Belirsizliği gösterin:** Tek bir sayı yerine tahmin aralığı verin.
        4. **Yapısal değişimlere dikkat edin:** Kriz, kampanya, fiyat değişimi veya enflasyon geçmiş örüntüyü bozabilir.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 7 örnek"

    | Sektör | Tahmin edilen | Kullanım |
    |---|---|---|
    | Perakende | Ürün bazında haftalık talep | Stok ve sipariş planlama |
    | Enerji | Saatlik elektrik tüketimi | Üretim planlama, piyasa teklifleri |
    | Lojistik | Günlük gönderi hacmi | Kurye ve araç planlama |
    | Sağlık | Acil servis başvuruları | Vardiya planlama |
    | Finans | Nakit akışı | Likidite yönetimi |
    | Turizm | Doluluk oranları | Dinamik fiyatlama |
    | Çağrı merkezi | Saatlik çağrı sayısı | Personel planlama |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (11 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Zaman serisi | Time series | Zaman sırasına göre kaydedilmiş gözlemler |
    | Eğilim / mevsimsellik | Trend / seasonality | Uzun dönem yönü / tekrarlanan örüntü |
    | Üstel düzeltme | Exponential smoothing (ETS) | Ağırlıklı ortalama tabanlı tahmin |
    | ARIMA | ARIMA | Otoregresif bütünleşik hareketli ortalama modeli |
    | Durağanlık | Stationarity | Ortalama ve varyansın zamanla değişmemesi |
    | Tahmin ufku | Forecast horizon | Kaç dönem ileri tahmin yapıldığı |
    | Tahmin aralığı | Prediction interval | Gelecek değerin olası aralığı |
    | Ortalama mutlak yüzde hata | MAPE | Tahmin hatasının yüzdesel ortalaması |
    | Naif / kıyas modeli | Naive / benchmark model | Karşılaştırma için en basit tahmin |
    | Geriye dönük sınama | Backtesting | Modeli geçmiş dönemlerde deneme |
    | Kohort analizi | Cohort analysis | Aynı dönemde başlayan grupları izleme |

## Uygulama: aynı tahmin, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva108_satis_tahmini.ipynb) Python örneğini tarayıcıda çalıştırın: [`satis_tahmini`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva108_satis_tahmini.ipynb)

!!! question "Problem"
    `aylik_satis.csv` dosyasında 2024-01 ile 2025-12 arasındaki **24 aylık ciro** var. Finans ekibi 2026'nın ilk çeyreği için bütçe yapacak.

    1. Üç araçta da aynı model ailesini kullanın: **ETS(A,A,A)**. Bu model toplamsal hata, toplamsal eğilim ve 12 aylık toplamsal mevsimsellik içerir.
    2. 2026 Ocak, Şubat ve Mart cirosunu tahmin edin.
    3. Tahminleri `aylik_satis_2026_ilk_ceyrek.csv` dosyasındaki **gerçekleşen** değerlerle karşılaştırıp MAPE hesaplayın.
    4. Sonucu, "geçen yılın aynı ayı × yıllık büyüme" kıyas modeliyle karşılaştırın.

=== "Python (statsmodels)"

    ```python
    --8<-- "ornekler/bva108/python/satis_tahmini.py"
    ```

=== "R (forecast)"

    ```r
    --8<-- "ornekler/bva108/r/satis_tahmini.R"
    ```

=== "Excel (TAHMİN.ETS)"

    Hazır dosya: [`ornekler/bva108/excel/satis_tahmini.xlsx`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/raw/main/ornekler/bva108/excel/satis_tahmini.xlsx)

    | Hücre | İngilizce Excel | Türkçe Excel |
    |---|---|---|
    | C26 (tahmin) | `=FORECAST.ETS(A26;$B$2:$B$25;$A$2:$A$25;12)` | `=TAHMİN.ETS(A26;$B$2:$B$25;$A$2:$A$25;12)` |
    | D26 (%95 aralık) | `=FORECAST.ETS.CONFINT(A26;$B$2:$B$25;$A$2:$A$25;0,95;12)` | `=TAHMİN.ETS.GVNARAL(A26;$B$2:$B$25;$A$2:$A$25;0,95;12)` |

    **Arayüzden:** Ay ve ciro sütunlarını seçin, *Veri > Tahmin Sayfası* (*Forecast Sheet*) seçeneğine tıklayın. Bitiş tarihini 2026-03 yapın, *Seçenekler* altında mevsimselliği 12 olarak girin. Excel tahmin grafiğini ve güven aralıklarını içeren yeni bir sayfa oluşturur.

    ```python
    --8<-- "ornekler/bva108/excel/excel_dosyasi_olustur.py"
    ```

**Sonuçlar ve gerçekleşenle karşılaştırma (TL)**

| Araç / model | Ocak 2026 | Şubat 2026 | Mart 2026 | MAPE |
|---|---:|---:|---:|---:|
| Python · statsmodels Holt-Winters (en küçük kareler) | 1.782.944 | 1.750.863 | 1.958.979 | %25,1 |
| R · `forecast::ets` AAA (en çok olabilirlik) | 1.611.342 | 1.631.727 | 1.798.079 | **%14,8** |
| Excel tipi `FORECAST.ETS` (LibreOffice ile hesaplandı) | 1.740.965 | 1.757.858 | 1.913.794 | %23,4 |
| Naif kıyas: 2025 aynı ay × 1,732 yıllık büyüme | 1.662.786 | 1.590.838 | 1.894.508 | %17,1 |
| **Gerçekleşen** | **1.409.145** | **1.374.121** | **1.612.889** | — |

!!! info "Bu tablodan çıkarılacak dört ders"
    1. **Aynı model ailesi, farklı sonuç:** Üç araç da ETS(A,A,A) kullanıyor. Ancak parametreleri farklı yöntemlerle tahmin ediyorlar (en küçük kareler veya en çok olabilirlik) ve başlangıç değerlerini farklı seçiyorlar. Yalnızca 24 aylık veride (iki mevsim döngüsü) bu farklar büyür. Microsoft Excel'in sonucu da LibreOffice'ten biraz farklı olabilir. Raporda **hangi aracın hangi ayarla kullanıldığını** yazmak bu yüzden önemlidir.
    2. **Basit kıyas modeli iki aracı geçti:** Naif mevsimsel model, Python ve Excel tahminlerinden daha başarılı. Karmaşık model, kıyas modelini geçemiyorsa kullanılmamalıdır.
    3. **Hepsi fazla iyimser:** 2025'in son çeyreğindeki sıçrama modelleri yukarı çekti. Oysa 2026 başında müşteri kaybı arttı ([BVA104](bva104-makine-ogrenmesinin-temelleri.md)). Geçmiş örüntüye dayanan modeller **yapısal değişimi göremez**. Bu yüzden tahminler mutlaka iş bilgisiyle birlikte yorumlanmalıdır.
    4. **Nominal ve reel ayrımı:** Cironun bir kısmı fiyat artışından geliyor (aylık ~%2,2). Enflasyondan arındırılmış (reel) seriyle modellemek eğilimi daha doğru gösterebilir.

??? tip "Kendiniz deneyin"
    1. Ciro yerine **logaritmasını** modelleyin (çarpımsal mevsimsellik). MAPE iyileşiyor mu?
    2. R'da `auto.arima(seri)` ve `ets(seri)` (otomatik model seçimi) ile deneyin.
    3. Seriyi aylık %2,2 enflasyonla reel değerlere çevirip yeniden tahmin edin.
    4. Yönlendirici analitiğe geçin: Tahmin aralığının üst sınırına göre ne kadar stok tutulmalı?

??? info "Neden bu üç araç?"

    - **Python (statsmodels, Prophet, sktime, Darts):** Otomasyon ve çok sayıda seriyi aynı anda tahmin etmek için.
    - **R (forecast, fable):** Zaman serisi tahmininde akademik ve uygulamalı standart. Rob Hyndman'ın ücretsiz kitabıyla birlikte öğrenmenin en iyi yolu.
    - **Excel (TAHMİN.ETS, Tahmin Sayfası):** Finans ve bütçe ekiplerinin en sık kullandığı tahmin aracı. Tek tıkla grafik ve güven aralığı üretir.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Zaman serisi temel modelleri:** Büyük dil modellerine benzer biçimde çok sayıda seri üzerinde önceden eğitilmiş modeller (Amazon Chronos, Google TimesFM, Nixtla TimeGPT) "sıfır atışla" (*zero-shot*) tahmin yapabiliyor. Yine de güçlü klasik yöntemleri her zaman geçmiyorlar. Kıyaslama hâlâ şart.
    - **Büyük ölçekli tahmin yarışmalarının dersleri:** M5 yarışmasında, ağaç tabanlı makine öğrenmesi yöntemleri (LightGBM) çok sayıda hiyerarşik seride klasik yöntemleri geçti (Makridakis ve diğ., 2022).
    - **Olasılıksal tahmin:** Tek sayı yerine dağılım (ör. %10, %50, %90 nicelikleri) raporlamak stok ve risk kararlarında standart hâle geliyor.
    - **Tanılayıcı analitikte nedensel çıkarım:** "Kampanya satışları gerçekten artırdı mı?" sorusu için fark-içinde-fark ve sentetik kontrol yöntemleri kullanılıyor.

## Kariyer araçları

### Kopya kağıdı: tahmin hata ölçütleri

| Ölçüt | Formül (özet) | Ne zaman? |
|---|---|---|
| MAE | Ortalama \|hata\| | Aynı birimde anlaşılır hata |
| RMSE | √(ortalama hata²) | Büyük hataları daha çok cezalandırmak için |
| MAPE | Ortalama \|hata / gerçek\| × 100 | Yöneticiye yüzde olarak anlatmak için (gerçek değer 0'a yakınsa kullanılmaz) |
| MASE | MAE / naif modelin MAE'si | Serileri ve modelleri adil karşılaştırmak için (1'in altı naiften iyidir) |

??? question "Mülakat soruları"

    ??? question "Tahmin modelinizi nasıl değerlendirirsiniz?"
        Zaman sırasını bozmadan eğitim ve test dönemlerine ayırırım (rastgele bölme yapmam). Kayan pencereyle birden fazla dönemde geriye dönük sınama yaparım. MAE/MAPE gibi ölçütleri naif bir kıyas modeliyle karşılaştırırım. Tahmin aralıklarının kapsama oranını (%95 aralığın gerçekten %95 oranında tutup tutmadığını) da kontrol ederim.

    ??? question "Zaman serisinde neden rastgele eğitim-test bölmesi yapılmaz?"
        Rastgele bölme, modelin gelecekteki gözlemlerden öğrenmesine yol açar (veri sızıntısı). Gerçekte tahmin yaparken geleceği bilmeyiz. Bu yüzden test dönemi her zaman eğitim döneminden sonra gelmelidir.

    ??? question "Kampanya döneminde tahmin modeli neden yanılır, ne yaparsınız?"
        Model, geçmişte benzer kampanyaları görmediyse etkiyi bilemez. Kampanya takvimini modele açıklayıcı değişken olarak eklerim (ör. tatil/indirim günü göstergesi). Model yapamıyorsa tahmine uzman görüşüyle düzeltme yapar ve bunu belgelerim.

??? note "Ücretsiz eğitim"

    - Hyndman, R. J. ve Athanasopoulos, G. *Forecasting: Principles and Practice* (3. baskı, ücretsiz çevrim içi; Python sürümü de var).
    - **Kaggle Learn — Time Series** kursu.
    - **Nixtla** açık kaynak kütüphanelerinin (StatsForecast, NeuralForecast) belgeleri.

??? note "Portfolyo projesi önerisi"

    > **"Kategori Bazında Talep Tahmini Panosu":** Ortak veri setinden altı kategorinin aylık satış adedini çıkarın. Her kategori için naif, ETS ve ARIMA modellerini kayan pencereyle karşılaştırın. En iyi modeli otomatik seçen bir betik yazın ve sonuçları bir panoya aktarın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (8)"

    **Akademik ve ders kitapları**

    - Hyndman, R. J. ve Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3. baskı). OTexts. Ücretsiz: <https://otexts.com/fpp3/>
    - Makridakis, S., Spiliotis, E. ve Assimakopoulos, V. (2022). M5 accuracy competition: Results, findings, and conclusions. *International Journal of Forecasting, 38*(4), 1346–1364. <https://doi.org/10.1016/j.ijforecast.2021.11.013>
    - Petropoulos, F. ve diğ. (2022). Forecasting: theory and practice. *International Journal of Forecasting, 38*(3), 705–871. <https://doi.org/10.1016/j.ijforecast.2021.11.001>
    - Ansari, A. F. ve diğ. (2024). Chronos: Learning the Language of Time Series. *Transactions on Machine Learning Research*. <https://arxiv.org/abs/2403.07815>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - statsmodels. *Exponential smoothing*. <https://www.statsmodels.org/stable/examples/notebooks/generated/exponential_smoothing.html>
    - Hyndman, R. J. ve diğ. *forecast* R paketi. <https://pkg.robjhyndman.com/forecast/>
    - Microsoft. *Excel'de tahmin işlevleri (FORECAST.ETS)*. <https://support.microsoft.com/en-us/office/forecasting-functions-reference-897a2fe9-6595-4680-a0b0-93e0308d5f6e>

    **Uygulayıcı deneyimi**

    - Taylor, S. J. ve Letham, B. (2018). Forecasting at Scale. *The American Statistician, 72*(1), 37–45. (Facebook Prophet'in tanıtımı) <https://doi.org/10.1080/00031305.2017.1380080>
