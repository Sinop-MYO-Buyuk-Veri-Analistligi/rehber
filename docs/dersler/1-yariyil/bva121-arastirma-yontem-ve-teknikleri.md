---
title: BVA121 Araştırma Yöntem ve Teknikleri
description: Araştırma tasarımı, örnekleme, ölçek geliştirme, güvenilirlik, anket analizi ve kaynak yönetimi; aynı anket analizi SPSS, jamovi ve R ile.
---

# BVA121 · Araştırma Yöntem ve Teknikleri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>SPSS · jamovi · R</span></div>

- Soruyu araştırılabilir yap, örneklemi seç, iyi bir anket hazırla.
- **Uygulama:** aynı anket verisini SPSS, jamovi ve R ile analiz et.
- Ölçeğin güvenilirliğini sına, sonuçları doğru raporla.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ4, PÇ8, PÇ14</p>
</div>

## Ders neyi öğretir?

??? info "Devamını oku"

    Araştırma, **sistematik ve tekrarlanabilir** biçimde soru yanıtlamaktır. Bir iş raporu da bilimsel makale de aynı iskelete dayanır:

    ```mermaid
    flowchart LR
        A[Problem ve<br/>araştırma sorusu] --> B[Literatür<br/>taraması]
        B --> C[Hipotez /<br/>kavramsal model]
        C --> D[Desen ve<br/>örneklem]
        D --> E[Veri toplama<br/>aracı]
        E --> F[Analiz]
        F --> G[Yorum ve<br/>raporlama]
    ```

??? info "Araştırma türleri"

    | Tür | Soru | Örnek |
    |---|---|---|
    | Nicel (sayısal) | "Ne kadar? Fark var mı? İlişkili mi?" | Anket, deney, kayıt verisi analizi |
    | Nitel | "Neden? Nasıl deneyimleniyor?" | Görüşme, odak grup, içerik analizi |
    | Karma yöntem | İkisini birleştirir | Anket sonrası seçilmiş katılımcılarla görüşme |

    Nicel araştırma desenleri **betimsel** (durum tespiti), **ilişkisel** (korelasyon) ve **deneysel** (neden-sonuç; rastgele atama ile) olarak ayrılır. Yalnızca deneysel desen **nedensellik** iddiası taşıyabilir.

??? info "Örnekleme"

    - **Olasılıklı örnekleme:** Basit rastgele, tabakalı, küme. Sonuçlar anakütleye genellenebilir.
    - **Olasılıksız örnekleme:** Kolayda, amaçlı, kartopu. Hızlıdır ama genellenebilirlik sınırlıdır. Sosyal medyada paylaşılan anketlerin çoğu bu türdendir.

??? info "Ölçme: geçerlik ve güvenilirlik"

    - **Geçerlik** (*validity*): Araç ölçmek istediği şeyi mi ölçüyor? (Kapsam, yapı ve ölçüt geçerliği.)
    - **Güvenilirlik** (*reliability*): Araç tutarlı sonuç veriyor mu? Likert ölçeklerinde iç tutarlılık genellikle **Cronbach alfa** ile raporlanır. 0,70 üstü kabul edilebilir sayılır. Ancak alfanın tek başına bir "kalite belgesi" olmadığı, madde sayısından etkilendiği unutulmamalıdır (Taber, 2018).

    !!! warning "Araştırma etiği ve KVKK"
        İnsan katılımcılı araştırmalarda **bilgilendirilmiş onam**, gönüllülük ve gizlilik esastır. Üniversitede yapılan anket çalışmaları için genellikle **etik kurul izni** gerekir. Kişisel veri topluyorsanız KVKK'ya göre **aydınlatma metni** sunmanız zorunludur. Gerekmeyen kişisel veriyi (ad, telefon, T.C. kimlik no) hiç toplamayın. Ayrıntı: [KVKK ve Veri Koruma](../../hukuk-ve-etik/kvkk.md).

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Araştırma | Yöntem |
    |---|---|---|
    | Pazar araştırması şirketleri | Marka bilinirliği, müşteri memnuniyeti | Anket, tabakalı örneklem, SPSS |
    | E-ticaret / teknoloji | Kullanıcı deneyimi (UX) araştırması | Görüşme + anket + A/B testi |
    | Kamu (TÜİK, bakanlıklar) | Hanehalkı ve işgücü araştırmaları | Olasılıklı örnekleme, ağırlıklandırma |
    | Sağlık | Hasta memnuniyeti, klinik araştırmalar | Ölçek geliştirme, deneysel desen |
    | İnsan kaynakları | Çalışan bağlılığı anketi | Likert ölçeği, güvenilirlik analizi |
    | Akademi | Tez ve makale | Tüm desenler; APA raporlama |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Araştırma sorusu / hipotez | Research question / hypothesis | Yanıtlanacak soru / sınanacak önerme |
    | Bağımlı / bağımsız değişken | Dependent / independent variable | Sonuç / neden olduğu düşünülen değişken |
    | Örneklem çerçevesi | Sampling frame | Örneklemin seçildiği liste |
    | Tabakalı örnekleme | Stratified sampling | Alt gruplardan orantılı seçim |
    | Likert ölçeği | Likert scale | 1–5 arası katılım derecesi |
    | Geçerlik / güvenilirlik | Validity / reliability | Doğru şeyi ölçmek / tutarlı ölçmek |
    | İç tutarlılık | Internal consistency | Maddelerin birbirine uyumu (Cronbach alfa) |
    | Bilgilendirilmiş onam | Informed consent | Katılımcının bilerek kabulü |
    | Çapraz tablo | Cross-tabulation | İki kategorik değişkenin birlikte dağılımı |
    | Tek yönlü varyans analizi | One-way ANOVA | 3+ grubun ortalamalarını karşılaştırma |
    | Kaynakça yöneticisi | Reference manager | Zotero, Mendeley, EndNote |
    | Atıf stili | Citation style | APA 7, IEEE, Chicago |

## Uygulama: aynı anket, üç analiz aracı

!!! question "Problem"
    Karadeniz Ticaret 300 müşteriye 5 maddelik bir memnuniyet anketi uyguladı (`ornekler/bva121/anket_yanitlari.csv`, sentetik veri):

    | Madde | İfade (1 = Kesinlikle katılmıyorum … 5 = Kesinlikle katılıyorum) |
    |---|---|
    | m1 | Ürünler açıklamalara uygundur. |
    | m2 | Kargo süresi beklentimi karşılar. |
    | m3 | Fiyatlar kaliteye göre makuldür. |
    | m4 | Müşteri hizmetleri sorunumu çözer. |
    | m5 | Genel olarak alışverişimden memnunum. |

    Ayrıca katılımcının alışveriş kanalı ve "bizi tavsiye eder misiniz?" (Evet/Hayır) yanıtı var.

    1. Ölçeğin **güvenilirliğini** (Cronbach alfa) hesaplayın.
    2. Memnuniyet puanının **kanala göre** farklı olup olmadığını tek yönlü ANOVA ile sınayın.
    3. Kanal ile tavsiye etme arasındaki ilişkiyi **ki-kare** testiyle inceleyin.

=== "SPSS"

    **Menüden:**

    - Güvenilirlik: *Analyze > Scale > Reliability Analysis* (*Analiz > Ölçek > Güvenilirlik Analizi*), m1–m5'i seçin, Model: *Alpha*.
    - Ölçek puanı: *Transform > Compute Variable* → `memnuniyet = MEAN(m1 to m5)`.
    - ANOVA: *Analyze > Compare Means > One-Way ANOVA*.
    - Ki-kare: *Analyze > Descriptive Statistics > Crosstabs > Statistics > Chi-square*.

    **Sözdizimi** (GNU PSPP ile otomatik test edildi):

    ```spss
    --8<-- "ornekler/bva121/spss/anket_analizi.sps"
    ```

=== "jamovi"

    **jamovi** ücretsiz, açık kaynaklı ve SPSS'e benzeyen bir arayüze sahiptir. Arka planda R kullanır. İndirme: <https://www.jamovi.org>

    1. **☰ > Open** ile `anket_yanitlari.csv` dosyasını açın. m1–m5 sütunlarının türünü *Ordinal* veya *Continuous* olarak kontrol edin.
    2. **Factor > Reliability Analysis:** m1–m5'i *Items* kutusuna taşıyın. *Cronbach's α* ve *Item-rest correlation* seçeneklerini işaretleyin.
    3. **Data > Compute** ile yeni bir değişken oluşturun: `memnuniyet = MEAN(m1, m2, m3, m4, m5)`.
    4. **ANOVA > One-Way ANOVA:** Dependent: `memnuniyet`, Grouping: `kanal`. *Post-Hoc Tests* sekmesinde Tukey'i seçerek hangi kanalların farklı olduğunu görün.
    5. **Frequencies > Independent Samples (χ² test of association):** Rows: `kanal`, Columns: `tavsiye`. *Cells* altında *Row* yüzdelerini açın.

    jamovi'nin artısı, sonuç tablolarının **APA biçimine yakın** üretilmesi ve analizin `.omv` dosyasında veriyle birlikte saklanmasıdır.

=== "R"

    ```r
    --8<-- "ornekler/bva121/r/anket_analizi.R"
    ```

**Sonuçlar** (R ve SPSS/PSPP aynı değerleri verdi):

| Analiz | Sonuç | Yorum |
|---|---|---|
| Güvenilirlik | Cronbach α = 0,84 (5 madde) | Ölçek iç tutarlılığı iyi düzeyde |
| Kanala göre memnuniyet | Mobil 3,23 · Web 3,12 · Pazaryeri 2,68 | Pazaryeri müşterileri daha az memnun |
| Tek yönlü ANOVA | F(2, 297) = 10,92; p < 0,001 | Kanallar arası fark anlamlı |
| Ki-kare (kanal × tavsiye) | χ²(2) = 5,40; p = 0,067 | α = 0,05'te anlamlı değil; Pazaryeri'nde "Evet" oranı %34 iken diğerlerinde ~%50 |

!!! info "Rapor cümlesi (APA tarzı)"
    Memnuniyet ölçeğinin iç tutarlılığı yüksektir (α = .84). Tek yönlü varyans analizi, memnuniyet puanlarının alışveriş kanalına göre anlamlı biçimde farklılaştığını göstermiştir, *F*(2, 297) = 10.92, *p* < .001. Kanal ile tavsiye etme arasındaki ilişki ise anlamlılık sınırına yakın ancak anlamlı değildir, χ²(2, *N* = 300) = 5.40, *p* = .067.

??? tip "Kendiniz deneyin"
    1. ANOVA sonrası hangi kanal çiftlerinin farklı olduğunu bulun: R'da `TukeyHSD(anova_modeli)`, SPSS'te `/POSTHOC=TUKEY`.
    2. m3 maddesini ölçekten çıkarınca alfa nasıl değişiyor? (SPSS: *Cronbach's Alpha if Item Deleted*)
    3. Anket verisini üreten `anket_verisi_uret.py` dosyasında örneklemi 100'e düşürün. Ki-kare ve ANOVA sonuçları nasıl etkileniyor? Bu, **istatistiksel güç** kavramını gösterir.

??? info "Neden bu araçlar?"

    **Analiz için:** SPSS, Türkiye'de sosyal bilimler, sağlık ve pazar araştırmasında en yaygın paket programdır ve programın ders içeriğinde yer alır. **jamovi** aynı analizleri ücretsiz yapar ve öğrencilerin lisans sorunu yaşamadan çalışmasını sağlar. **R** ise tekrarlanabilir, betik tabanlı analizin ve akademik yayıncılığın güçlü dilidir.

    **Veri toplama ve kaynak yönetimi için üçlüler:**

    | İş | Araç 1 | Araç 2 | Araç 3 |
    |---|---|---|---|
    | Çevrim içi anket | **Google Forms** (ücretsiz, hızlı) | **Microsoft Forms** (kurumsal Microsoft 365 hesabıyla) | **LimeSurvey** (açık kaynak; verinin kendi sunucunuzda tutulabilmesi KVKK açısından avantaj) |
    | Kaynakça yönetimi | **Zotero** (ücretsiz, açık kaynak) | **Mendeley** (ücretsiz, Elsevier) | **EndNote** (ücretli, kurumsal lisans) |

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Açık bilim:** Verinin, analiz kodunun ve ön kaydın (*pre-registration*) paylaşılması (OSF, Zenodo) yaygınlaşıyor. Bu rehberdeki gibi kodla yapılan analizler bu nedenle değer kazanıyor.
    - **Yapay zekâ ile literatür taraması:** Elicit, Consensus, Semantic Scholar gibi araçlar makale bulma ve özetlemede kullanılıyor. Ancak dil modellerinin **var olmayan kaynak uydurabildiği** (halüsinasyon) iyi bilinen bir sorundur. Her kaynağı DOI üzerinden doğrulayın.
    - **Yapay zekâ beyanı:** Pek çok dergi ve üniversite, yazım veya analizde yapay zekâ kullanıldıysa bunun açıkça beyan edilmesini istiyor.
    - **Anket kalitesi sorunları:** Çevrim içi panellerde botlar ve dikkatsiz yanıtlar arttı. Dikkat kontrol soruları ve yanıt süresi filtreleri standart uygulama hâline geliyor.

## Kariyer araçları

### Kopya kağıdı: iyi anket sorusunun 7 kuralı

1. **Tek soru, tek konu:** "Kargo hızlı ve ucuz mu?" iki sorudur.
2. **Yönlendirme yok:** "Harika hizmetimizi nasıl buldunuz?" yerine "Hizmetimizi nasıl değerlendirirsiniz?"
3. **Herkesin anlayacağı dil:** Teknik terim yok.
4. **Dengeli ölçek:** Olumlu ve olumsuz seçenek sayısı eşit olsun.
5. **"Fikrim yok" seçeneği** gerektiğinde bulunsun.
6. **Hassas sorular sona:** Gelir, sağlık gibi sorular güven oluştuktan sonra gelsin.
7. **Pilot uygulama:** Anketi 5–10 kişiyle deneyip anlaşılmayan soruları düzeltin.

??? note "Türkçe akademik kaynak bulma"

    | Kaynak | Ne bulunur? |
    |---|---|
    | **TR Dizin** (TÜBİTAK ULAKBİM) | Türkiye'deki hakemli dergilerin dizini |
    | **DergiPark** | Türk akademik dergilerinin tam metinleri |
    | **YÖK Ulusal Tez Merkezi** | Yüksek lisans ve doktora tezleri |
    | **Google Akademik** | Çok disiplinli tarama, atıf sayıları |
    | **TÜİK Veri Portalı** | Resmî istatistikler |

??? question "Mülakat soruları"

    ??? question "Anket sonuçlarını tüm müşterilere genelleyebilir misiniz?"
        Örneklem olasılıklı yöntemle seçildiyse ve yanıt oranı yeterliyse belirli bir hata payıyla genelleyebilirim. Anket yalnızca sosyal medyada paylaşıldıysa (kolayda örnekleme), sonuçlar yalnızca yanıt verenleri temsil eder. Bunu raporda açıkça sınırlılık olarak yazarım.

    ??? question "Cronbach alfa 0,95 çıktı. Bu çok iyi demek mi?"
        Her zaman değil. Çok yüksek alfa, maddelerin birbirinin tekrarı olduğuna (gereksiz madde) işaret edebilir. Alfa ayrıca madde sayısı arttıkça yükselir. Bu yüzden madde-toplam korelasyonlarına ve ölçeğin geçerliğine de bakmak gerekir.

    ??? question "Korelasyonel bir araştırmada 'X, Y'yi artırıyor' diyebilir misiniz?"
        Hayır. İlişkisel desen nedensellik kanıtlamaz. "X ile Y arasında pozitif yönde ilişki bulunmuştur" demek doğrudur. Nedensellik için rastgele atamalı deney veya uygun nedensel çıkarım yöntemleri gerekir.

??? note "Portfolyo projesi önerisi"

    > **"Öğrenci Dijital Beceri Anketi":** Sınıf arkadaşlarınızla (etik ilkelere uyarak, anonim) kısa bir anket hazırlayın. Google Forms ile toplayın, jamovi veya R ile güvenilirlik ve grup karşılaştırması yapın. Sonuçları APA biçiminde iki sayfalık bir rapora dönüştürün. Anket formunu, anonim veriyi ve analiz kodunu GitHub'da paylaşın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (12)"

    **Akademik ve ders kitapları**

    - Creswell, J. W. ve Creswell, J. D. (2023). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (6. baskı). SAGE.
    - American Psychological Association (2020). *Publication Manual of the American Psychological Association* (7. baskı). <https://apastyle.apa.org>
    - Taber, K. S. (2018). The Use of Cronbach's Alpha When Developing and Reporting Research Instruments in Science Education. *Research in Science Education, 48*, 1273–1296. <https://doi.org/10.1007/s11165-016-9602-2>
    - Field, A. (2024). *Discovering Statistics Using IBM SPSS Statistics* (6. baskı). SAGE.
    - Navarro, D. J. ve Foxcroft, D. R. (2022). *Learning Statistics with jamovi: A Tutorial for Psychology Students and Other Beginners*. Ücretsiz: <https://www.learnstatswithjamovi.com/>
    - Büyüköztürk, Ş., Kılıç Çakmak, E., Akgün, Ö. E., Karadeniz, Ş. ve Demirel, F. *Bilimsel Araştırma Yöntemleri*. Pegem Akademi (2016 sonrası güncel baskılar).

    **Sektörel kaynaklar ve resmi belgeler**

    - KVKK (2018). *Aydınlatma Yükümlülüğünün Yerine Getirilmesinde Uyulacak Usul ve Esaslar Hakkında Tebliğ*. <https://www.kvkk.gov.tr>
    - jamovi projesi. *jamovi* [Bilgisayar yazılımı]. <https://www.jamovi.org>
    - LimeSurvey. *Kullanım kılavuzu*. <https://manual.limesurvey.org>
    - Zotero. *Belgeler*. <https://www.zotero.org/support/>
    - TÜBİTAK ULAKBİM. *TR Dizin*. <https://trdizin.gov.tr> · *DergiPark*. <https://dergipark.org.tr> · YÖK. *Ulusal Tez Merkezi*. <https://tez.yok.gov.tr>

    **Uygulayıcı deneyimi**

    - Open Science Framework. *Ön kayıt (preregistration) rehberi*. <https://www.cos.io/initiatives/prereg>
