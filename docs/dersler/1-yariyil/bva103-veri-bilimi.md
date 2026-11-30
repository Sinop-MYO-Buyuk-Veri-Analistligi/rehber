---
title: BVA103 Veri Bilimi
description: Veri bilimi yaşam döngüsü, veri kalitesi, veri temizleme ve keşifsel analiz; aynı uygulama Python, R ve Power Query ile.
---

# BVA103 · Veri Bilimi

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Zorunlu</span><span>5 AKTS</span><span>Python (pandas) · R (tidyverse) · Power Query</span></div>

- Veri biliminin büyük kısmı soruyu doğru sormak ve veriyi temizlemektir.
- **Uygulama:** kirli müşteri tablosunu Python, R ve Power Query ile temizle.
- Veri kalitesinin boyutları ve keşifsel analizin adımları.

<p class="pc">Program çıktılarına katkı: PÇ12 · ardından PÇ1, PÇ4, PÇ8, PÇ13, PÇ14</p>
</div>

## Ders neyi öğretir?

**Veri bilimi**, veriden güvenilir bilgi ve karar üretmek için istatistik, programlama ve alan bilgisini birleştiren disiplindir. "Veri bilimci" kelimesi çoğu zaman makine öğrenmesini çağrıştırır. Oysa sahadaki işin büyük kısmı soruyu doğru tanımlamak, veriyi bulmak, temizlemek ve sonucu anlaşılır biçimde anlatmaktır.

??? info "Bir veri projesinin adımları"

    Sektörde en yaygın süreç modeli **CRISP-DM**'dir (Veri Madenciliği için Sektörler Arası Standart Süreç). Model ilk olarak 1999'da yayımlandı ama hâlâ temel referanstır. Martínez-Plumed ve diğerlerinin (2021) incelemesi, modelin günümüz veri bilimi projelerine nasıl uyarlandığını tartışır.

    ```mermaid
    flowchart LR
        A[İşi anlama<br/>Soru ne?] --> B[Veriyi anlama<br/>Ne var, ne eksik?]
        B --> C[Veriyi hazırlama<br/>Temizle, birleştir]
        C --> D[Modelleme / Analiz]
        D --> E[Değerlendirme<br/>Soruyu yanıtladı mı?]
        E --> F[Yayına alma<br/>Rapor, pano, model]
        E -.yeniden.-> A
        C -.eksik veri.-> B
    ```

??? info "Veri tipleri ve "düzenli veri""

    - **Yapılandırılmış** (tablo: satır ve sütun), **yarı yapılandırılmış** (JSON, XML, log) ve **yapılandırılmamış** (metin, görüntü, ses) veri.
    - **Ölçek türleri:** sınıflayıcı (il, kanal), sıralayıcı (memnuniyet: düşük-orta-yüksek), aralık (sıcaklık) ve oran (gelir, yaş). Hangi istatistiği kullanacağınızı ölçek türü belirler.
    - **Düzenli (tidy) veri** ilkesi: her değişken bir sütun, her gözlem bir satır, her gözlem birimi bir tablodur (Wickham ve diğ., 2023). Analiz araçlarının çoğu veriyi bu biçimde bekler.

??? info "Veri kalitesinin boyutları"

    | Boyut | Soru | Ortak veri setindeki örnek |
    |---|---|---|
    | Doğruluk (accuracy) | Değer gerçeği yansıtıyor mu? | Yaşı 140 veya -5 olan müşteri |
    | Tamlık (completeness) | Eksik değer var mı? | 46 müşterinin yaşı boş |
    | Tutarlılık (consistency) | Aynı şey hep aynı biçimde mi yazılmış? | "İSTANBUL", " istanbul ", "Istanbul" |
    | Tekillik (uniqueness) | Aynı kayıt iki kez var mı? | 20 kopya satır |
    | Geçerlilik (validity) | Değer kurala uygun mu? | "14.03.2025" ve "2025-03-14" karışık tarih biçimi |
    | Güncellik (timeliness) | Veri yeterince güncel mi? | Son sipariş tarihi raporlama tarihine yakın mı? |

    Bu sınıflandırma DAMA'nın veri yönetimi bilgi kümesinde (DAMA-DMBOK, 2017) yer alan kalite boyutlarına dayanır.

    !!! warning "Etik hatırlatma (PÇ8)"
        Veri bilimi kişisel veriyle çalışır. Toplama amacı dışında kullanım, ayrımcı sonuç üreten modeller ve yetersiz anonimleştirme hem hukuki hem etik sorundur. Ayrıntı: [KVKK ve Veri Koruma](../../hukuk-ve-etik/kvkk.md).

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | İş sorusu | Veri bilimi adımı |
    |---|---|---|
    | Perakende / e-ticaret | Hangi müşteri grubu kampanyaya yanıt veriyor? | Segmentasyon, A/B testi |
    | Bankacılık | Kredi başvurusu riskli mi? | Veri hazırlama, sınıflandırma modeli, açıklanabilirlik |
    | Telekomünikasyon | Hangi abone operatör değiştirecek? | Kayıp (churn) tahmini |
    | Sağlık | Acil servise başvuru yoğunluğu hangi saatlerde artıyor? | Zaman serisi analizi |
    | Kamu | Hangi ilçede hangi hizmete talep artıyor? | Açık veri analizi, coğrafi analiz |
    | Enerji | Yarın saatlik elektrik tüketimi ne olur? | Tahmin modeli |

    Bu sorulardan hangisinde çalışırsanız çalışın, **zamanın önemli kısmı veriyi anlamaya ve hazırlamaya** gider. Bu dersteki uygulama tam olarak o kısımdır.

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Keşifsel veri analizi | Exploratory Data Analysis (EDA) | Veriyi özet ve grafiklerle tanıma |
    | Veri temizleme | Data cleaning / wrangling | Hatalı, eksik, tutarsız veriyi düzeltme |
    | Eksik değer | Missing value (NA, NaN, null) | Boş hücre |
    | Aykırı değer | Outlier | Diğerlerinden çok farklı gözlem |
    | Atama (doldurma) | Imputation | Eksik değeri tahmini bir değerle doldurma |
    | Birleştirme | Join / merge | İki tabloyu ortak anahtarla eşleme |
    | Gruplama ve özetleme | Group by / aggregate | Kategoriye göre toplam, ortalama |
    | Veri sözlüğü | Data dictionary | Sütunların anlamını açıklayan belge |
    | Veri soy ağacı | Data lineage | Verinin nereden gelip nasıl dönüştüğü |
    | Yeniden üretilebilirlik | Reproducibility | Aynı adımlarla aynı sonucu elde edebilme |
    | Veri sızıntısı | Data leakage | Modelin, gerçekte bilinemeyecek bilgiyi görmesi |
    | Bulanık eşleştirme | Fuzzy matching | Benzer ama birebir aynı olmayan metinleri eşleme |

## Uygulama: aynı problem, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva103_veri_temizleme_ve_kesif.ipynb) Python örneğini tarayıcıda çalıştırın: [`veri_temizleme_ve_kesif`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva103_veri_temizleme_ve_kesif.ipynb)

:material-account-group: **Kulüpte uygula:** Bu konu [Özverili Yapay Zekâ Kulübü](https://ozverili-yapay-zeka-kulubu.github.io/) atölyesinde adım adım çalışılıyor: [Pandas ile veri temizleme](https://ozverili-yapay-zeka-kulubu.github.io/atolyeler/01-pandas-ile-veri-temizleme/)

!!! question "Problem"
    `musteriler_ham.csv` dosyası kasıtlı olarak kirletilmiştir. Dosyada kopya satırlar, farklı yazılmış il adları, 140 ya da -5 gibi geçersiz yaşlar ve iki farklı tarih biçimi vardır.

    1. Veriyi temizleyin ve her adımda kaç kaydı düzelttiğinizi raporlayın.
    2. Temiz tabloyu siparişlerle birleştirip müşteri başına toplam harcamayı hesaplayın.
    3. **Hangi yaş grubu ve hangi coğrafi bölge müşteri başına daha çok harcıyor?**

=== "Python (pandas)"

    ```python
    --8<-- "ornekler/bva103/python/veri_temizleme_ve_kesif.py"
    ```

=== "R (tidyverse)"

    ```r
    --8<-- "ornekler/bva103/r/veri_temizleme_ve_kesif.R"
    ```

=== "Power Query (Excel / Power BI)"

    **Arayüzden adım adım:**

    1. Excel'de **Veri > Veri Al > Dosyadan > Metin/CSV** ile `musteriler_ham.csv` dosyasını seçin. Dosya kökenini **65001: Unicode (UTF-8)** yapın ve **Verileri Dönüştür**'e tıklayın.
    2. **Giriş > Satırları Kaldır > Yinelenenleri Kaldır**: kopya satırlar silinir.
    3. `sehir` sütununu seçin: **Dönüştür > Biçim > Kırp**.
    4. `yas` sütununun veri türünü **Ondalık Sayı** yapın. Hatalı hücreleri **Hataları Değiştir** ile `null` yapın. Ardından **Koşullu Sütun** ile 18–100 dışındaki değerleri `null` yapın.
    5. `iller.csv` dosyasını ayrı bir sorgu olarak yükleyin (adı `Iller`). Ana sorguda **Giriş > Sorguları Birleştir** seçin ve **Bulanık eşleştirme kullan** kutusunu işaretleyin. Benzerlik eşiğini 0,75 yapıp **Büyük/küçük harfi yoksay** seçeneğini açın.
    6. **Kapat ve Yükle > PivotTable** ile yaş grubu ve bölge özetini çıkarın.

    **Aynı adımların M kodu** (Gelişmiş Düzenleyici'ye yapıştırılabilir; Excel/Power BI dışında çalışmadığı için otomatik test edilmedi):

    ```powerquery
    --8<-- "ornekler/bva103/power-query/musteri_temizleme.pq"
    ```

**Python ve R çıktısı** (iki program da aynı sonucu üretti):

```text
Ham veri: 1867 satır
  - kopya satır silindi: 20
  - il adı düzeltildi: 49
  - geçersiz/eksik yaş: 51
  - tarih biçimi düzeltildi: 25

Yaş grubuna göre müşteri başına harcama (TL)      Bölgeye göre müşteri başına harcama (TL)
yas_grubu  musteri  ortalama_harcama              bolge              musteri  ortalama_harcama
18-24          258           13341                İç Anadolu             335           16383
25-34          536           13873                Güneydoğu Anadolu      130           15732
35-44          636           14654                Ege                    229           14688
45-54          286           12567                Doğu Anadolu            92           13992
55+             80           14074                Akdeniz                167           13647
                                                  Karadeniz              297           13486
                                                  Marmara                597           12048
```

!!! info "Sonucu nasıl yorumlamalı?"
    En çok müşteri Marmara'da olduğu hâlde **müşteri başına** harcama en düşük bölge yine Marmara. "Toplam" ile "ortalama" farklı soruları yanıtlar. Ayrıca bölgeler arası fark istatistiksel olarak anlamlı mı? Bu sorunun yanıtı [BVA107 İstatistik ve Olasılık](bva107-istatistik-ve-olasilik.md) dersinin konusudur.

!!! tip "Türkçe karakter tuzağı"
    Python'da `"İSTANBUL".lower()` sonucu `"istanbul"` değil, noktalı i ve ayrı bir birleşik nokta içeren `"i̇stanbul"` olur. Excel, veritabanları ve programlama dilleri Türkçe "I/ı" ve "İ/i" dönüşümünü farklı ele alır. Bu yüzden örneklerde il adları önce Türkçe harflerden arındırılmış bir **karşılaştırma anahtarına** çevrilip resmi il listesiyle eşleştirildi.

??? info "Neden bu üç araç?"

    - **Python (pandas):** Veri temizleme ve analizde sektör standardı. Programın ders içeriğinde Python ile veri madenciliği yer alıyor.
    - **R (tidyverse):** Okunaklı "boru hattı" (`|>`) yazımıyla istatistik odaklı ekiplerde ve akademide yaygın.
    - **Power Query:** Excel ve Power BI'ın içinde gelir, kod yazmadan tekrarlanabilir temizlik adımları kaydeder. Şirketlerde en çok kullanılan veri hazırlama aracıdır, çünkü Excel kullanan herkesin elinin altındadır. Programda Power BI ile iş zekâsı da öğretildiği için doğrudan işe yarar.

    | | Python (pandas) | R (tidyverse) | Power Query |
    |---|---|---|---|
    | Kod gerekir mi? | Evet | Evet | Hayır (isteğe bağlı M kodu) |
    | Büyük veri | Bellek sınırına kadar; ötesi için Polars/Spark | Bellek sınırına kadar; ötesi için arrow/duckdb | Excel'de ~1 milyon satır sınırı, Power BI'da daha fazlası |
    | Tekrarlanabilirlik | Betik (script) olarak | Betik / Quarto | Sorgu adımları dosyada saklanır |
    | En iyi olduğu iş | Otomasyon, makine öğrenmesine geçiş | İstatistiksel analiz ve raporlama | Ofis içi raporların hızlı temizliği |

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Yapay zekâ ile veri analizi:** ChatGPT, Gemini ve Claude gibi asistanlar yüklenen dosyayı kodla analiz edebiliyor. Excel'de ise Copilot ve 2025'te tanıtılan `=COPILOT()` fonksiyonu hücre içinden doğal dil komutu almayı sağlıyor. Bu araçlar hızlıdır ama **ürettikleri kodu ve sayıları doğrulamak** analistin işidir.
    - **Veri merkezli yapay zekâ (data-centric AI):** Model mimarisini değiştirmek yerine veri kalitesini artırmanın çoğu zaman daha fazla kazanç sağladığı görüşü yaygınlaştı.
    - **Yeni nesil veri çerçeveleri:** **Polars** ve **DuckDB**, tek bilgisayarda milyonlarca satırı pandas'tan çok daha hızlı işleyebiliyor ([BVA106](../2-yariyil/bva106-buyuk-veri-teknolojileri.md)).
    - **Veri belgeleme:** "Veri seti için bilgi kartı" (*datasheet*) yaklaşımı (Gebru ve diğ., 2021), verinin nasıl toplandığını ve sınırlarını belgelemeyi standart hâle getiriyor.
    - **Sentetik veri:** Gizlilik nedeniyle gerçek verinin paylaşılamadığı durumlarda, bu rehberdeki gibi üretilmiş veriler eğitim ve test için giderek daha çok kullanılıyor.

## Kariyer araçları

### Kopya kağıdı: veri temizlemede 10 temel işlem

| İşlem | pandas | dplyr / tidyverse | Power Query |
|---|---|---|---|
| Boyut | `df.shape` | `dim(df)` | Durum çubuğu |
| İlk satırlar | `df.head()` | `head(df)` | Önizleme |
| Eksik sayısı | `df.isna().sum()` | `colSums(is.na(df))` | Görünüm > Sütun kalitesi |
| Kopya sil | `df.drop_duplicates()` | `distinct(df)` | Yinelenenleri Kaldır |
| Filtre | `df[df.yas > 30]` | `filter(df, yas > 30)` | Filtre oku |
| Sütun seç | `df[["a", "b"]]` | `select(df, a, b)` | Sütunları Seç |
| Yeni sütun | `df.assign(x=...)` | `mutate(df, x = ...)` | Özel Sütun |
| Grupla-özetle | `df.groupby("il").agg(...)` | `group_by(il) \|> summarise(...)` | Gruplandır |
| Birleştir | `df.merge(b, on="id")` | `left_join(df, b, by = "id")` | Sorguları Birleştir |
| Tip dönüştür | `pd.to_numeric(..., errors="coerce")` | `as.numeric()` | Veri Türü |

??? question "Mülakat soruları"

    ??? question "Eksik değerleri nasıl ele alırsınız?"
        Önce eksikliğin **nedenini** anlamaya çalışırım. Rastgele mi oluşmuş, yoksa belirli bir grupta mı yoğunlaşıyor? Az ve rastgele eksik varsa satırı çıkarabilirim. Sayısal değişkende ortanca (medyan) ile doldurmak aykırı değerlere dayanıklıdır. Önemli değişkenlerde "eksik mi?" bilgisini ayrı bir sütunda saklarım, çünkü eksikliğin kendisi de bilgi taşıyabilir. Hangi yolu seçtiysem raporda belirtirim.

    ??? question "Ortalama ile ortanca (medyan) arasında ne zaman tercih yaparsınız?"
        Dağılım çarpıksa veya aykırı değer varsa (gelir, sepet tutarı) ortanca daha temsil edicidir. Simetrik dağılımlarda ikisi birbirine yakındır. Raporlarda ikisini birlikte vermek çoğu zaman en dürüst yaklaşımdır.

    ??? question "Inner join ile left join farkı nedir? Yanlış seçim analizi nasıl bozar?"
        Inner join yalnızca iki tabloda da eşleşen kayıtları tutar. Left join soldaki tablonun tüm kayıtlarını korur, eşleşmeyenlere boş değer koyar. Örneğin hiç sipariş vermemiş müşterileri hesaba katmak istiyorsanız left join kullanmalısınız. Inner join kullanırsanız müşteri başına ortalama harcama olduğundan yüksek çıkar.

    ??? question "Bir veri setine güvenip güvenmeyeceğinize nasıl karar verirsiniz?"
        Kaynağını ve toplanma yöntemini, veri sözlüğünü, güncelliğini ve kalite boyutlarını (tamlık, tutarlılık, tekillik, geçerlilik) kontrol ederim. Bilinen bir toplamla (ör. muhasebe cirosu) karşılaştırıp doğrularım. Şüpheli noktaları veri sahibine sorarım.

??? note "Portfolyo projesi önerisi"

    > **"Açık Veri Temizlik Raporu":** [Açık veri portallarından](../../kaynaklar/acik-veri-setleri.md) (TÜİK, İBB Açık Veri) gerçek bir tablo seçin. Kalite boyutlarına göre tanı koyun, temizleyin ve "önce–sonra" raporunu hem Python hem Power Query ile hazırlayın. Hangi aracın hangi adımda daha pratik olduğunu tartışın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (12)"

    **Akademik ve ders kitapları**

    - McKinney, W. (2022). *Python for Data Analysis* (3. baskı). O'Reilly. Ücretsiz çevrim içi: <https://wesmckinney.com/book/>
    - Wickham, H., Çetinkaya-Rundel, M. ve Grolemund, G. (2023). *R for Data Science* (2. baskı). O'Reilly. Ücretsiz: <https://r4ds.hadley.nz/>
    - VanderPlas, J. (2022). *Python Data Science Handbook* (2. baskı). O'Reilly. 1. baskı ücretsiz: <https://jakevdp.github.io/PythonDataScienceHandbook/>
    - Martínez-Plumed, F. ve diğ. (2021). CRISP-DM Twenty Years Later: From Data Mining Processes to Data Science Trajectories. *IEEE Transactions on Knowledge and Data Engineering, 33*(8), 3048–3061. <https://doi.org/10.1109/TKDE.2019.2962680>
    - Gebru, T. ve diğ. (2021). Datasheets for Datasets. *Communications of the ACM, 64*(12), 86–92. <https://doi.org/10.1145/3458723>
    - DAMA International (2017). *DAMA-DMBOK: Data Management Body of Knowledge* (2. baskı). Technics Publications.

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - pandas geliştirici ekibi. *pandas User Guide*. <https://pandas.pydata.org/docs/user_guide/>
    - Microsoft. *Power Query belgeleri*. <https://learn.microsoft.com/tr-tr/power-query/>
    - Microsoft. *Bulanık birleştirme (Fuzzy merge)*. <https://learn.microsoft.com/tr-tr/power-query/merge-queries-fuzzy-match>
    - Kaggle Learn. *Pandas* ve *Data Cleaning* kısa kursları (ücretsiz). <https://www.kaggle.com/learn>

    **Uygulayıcı deneyimi**

    - Çetinkaya-Rundel, M. ve Hardin, J. (2024). *Introduction to Modern Statistics* (2. baskı). OpenIntro. Ücretsiz: <https://www.openintro.org/book/ims/>
    - Grus, J. (2019). *Data Science from Scratch* (2. baskı). O'Reilly.
