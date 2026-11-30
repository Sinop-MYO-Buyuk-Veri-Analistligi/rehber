---
title: BVA107 İstatistik ve Olasılık
description: Betimsel istatistik, olasılık, güven aralığı ve hipotez testi; aynı A/B karşılaştırması Excel, SPSS ve Python ile.
---

# BVA107 · İstatistik ve Olasılık

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Zorunlu</span><span>4 AKTS</span><span>Excel · SPSS · Python (SciPy)</span></div>

- Veriyi özetle, belirsizliği ölç, "fark gerçek mi, şans mı?" sorusunu yanıtla.
- **Uygulama:** Mobil ve Web sepet tutarlarını Excel, SPSS ve Python ile karşılaştır.
- Güven aralığı ve hipotez testini doğru yorumlamak.

<p class="pc">Program çıktılarına katkı: PÇ4, PÇ14 · ardından PÇ1, PÇ12, PÇ16</p>
</div>

## Ders neyi öğretir?

İstatistik, **belirsizlik altında karar vermenin** bilimidir. Veri analistinin her raporunda üç soru vardır: *Ne oldu?* (betimsel istatistik), *Bu sonuç ne kadar güvenilir?* (çıkarımsal istatistik) ve *Bir sonraki adımda ne olabilir?* (olasılık ve tahmin).

??? info "Dört temel kavram"

    1. **Betimsel istatistik:** Merkez (ortalama, ortanca, tepe değer), yayılım (standart sapma, çeyrekler açıklığı) ve biçim (çarpıklık). Sepet tutarı gibi sağa çarpık verilerde ortalama, ortancadan belirgin biçimde büyük çıkar.
    2. **Olasılık ve dağılımlar:** Bernoulli/Binom (iade edildi mi?), Poisson (bir saatte gelen sipariş sayısı), Normal (ölçüm hataları). **Merkezî limit teoremi**, örneklem büyüdükçe örneklem ortalamalarının normale yaklaştığını söyler. Bu yüzden çarpık verilerde bile büyük örneklemde ortalamalar için t-testi kullanılabilir.
    3. **Güven aralığı:** "Ortalama sepet 2.525 TL" demek yerine "%95 güvenle 2.424 ile 2.626 TL arasında" demek, tahminin belirsizliğini de anlatır.
    4. **Hipotez testi:** Gözlenen farkın şans eseri ortaya çıkıp çıkamayacağını sınar. **p değeri**, "gerçekte fark yokken bu kadar (veya daha) büyük bir fark görme olasılığıdır". p değeri **farkın büyüklüğünü** veya önemini söylemez.

    !!! warning "p değeri hakkında altı ilke"
        Amerikan İstatistik Derneği (ASA) 2016'da p değerlerinin yanlış kullanımına karşı resmî bir bildirge yayımladı (Wasserstein ve Lazar, 2016). Özetle: p değeri hipotezin doğru olma olasılığı değildir. "p < 0,05" tek başına karar ölçütü olmamalıdır. Etki büyüklüğü ve güven aralığı her zaman raporlanmalıdır. Hangi analizlerin yapıldığı şeffafça belirtilmelidir.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 7 örnek"

    | Sektör | Soru | Yöntem |
    |---|---|---|
    | E-ticaret | Yeni ödeme sayfası dönüşüm oranını artırdı mı? | A/B testi, oran testi |
    | Bankacılık | Kredi temerrüt olasılığı nedir? | Olasılık modelleri, lojistik regresyon |
    | Sağlık | Yeni tedavi bekleme süresini kısalttı mı? | t-testi, Mann-Whitney U |
    | Üretim | Üretim hattı spesifikasyon dışına çıkıyor mu? | İstatistiksel süreç kontrolü (kontrol grafikleri) |
    | Pazar araştırması | Memnuniyet bölgelere göre farklı mı? | Ki-kare, ANOVA |
    | Sigorta | Gelecek yıl beklenen hasar sayısı? | Poisson dağılımı |
    | Kamu (TÜİK) | İşsizlik oranının hata payı nedir? | Örnekleme ve güven aralıkları |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (14 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Anakütle / örneklem | Population / sample | Tamamı / incelenen alt küme |
    | Ortalama / ortanca / tepe değer | Mean / median / mode | Merkezî eğilim ölçüleri |
    | Standart sapma / varyans | Standard deviation / variance | Yayılım ölçüleri |
    | Çeyrekler açıklığı | Interquartile range (IQR) | Ortadaki %50'nin genişliği |
    | Çarpıklık / basıklık | Skewness / kurtosis | Dağılımın biçimi |
    | Olasılık dağılımı | Probability distribution | Değerlerin olasılık haritası |
    | Güven aralığı | Confidence interval (CI) | Parametrenin olası aralığı |
    | Sıfır / alternatif hipotez | Null / alternative hypothesis (H0 / H1) | "Fark yok" / "fark var" |
    | p değeri | p-value | H0 doğruyken bu sonucu görme olasılığı |
    | Anlamlılık düzeyi | Significance level (α) | Genellikle 0,05 |
    | I. tip / II. tip hata | Type I / Type II error | Yanlış alarm / kaçırılan etki |
    | Güç | Statistical power | Gerçek etkiyi yakalama olasılığı |
    | Etki büyüklüğü | Effect size (Cohen d) | Farkın pratik büyüklüğü |
    | Parametrik olmayan test | Nonparametric test | Dağılım varsayımı gerektirmeyen test |

## Uygulama: aynı problem, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva107_kanal_sepet_testi.ipynb) Python örneğini tarayıcıda çalıştırın: [`kanal_sepet_testi`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva107_kanal_sepet_testi.ipynb)

!!! question "Problem"
    Pazarlama ekibi, Mobil uygulamadan gelen siparişlerin Web sitesinden gelenlere göre **daha küçük sepetli** olduğunu düşünüyor ve mobil için ayrı kampanya planlıyor. 2025 yılı verisiyle bu iddiayı sınayın:

    - H0: Mobil ve Web siparişlerinin ortalama tutarı eşittir.
    - H1: Ortalama tutarlar farklıdır (çift yönlü test, α = 0,05).

    Python betiği, Excel ve SPSS'in kullandığı `ornekler/bva107/siparis_tutarlari_2025.csv` dosyasını da üretir (4.776 sipariş).

=== "Excel"

    Hazır çalışma kitabı: [`ornekler/bva107/excel/kanal_sepet_testi.xlsx`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/raw/main/ornekler/bva107/excel/kanal_sepet_testi.xlsx). `Veri` sayfasında iki sütun vardır (A: Mobil, B: Web). `Analiz` sayfasındaki formüller:

    | Ölçü | İngilizce Excel | Türkçe Excel |
    |---|---|---|
    | n | `=COUNT(Veri!A:A)` | `=BAĞ_DEĞ_SAY(Veri!A:A)` |
    | Ortalama | `=AVERAGE(Veri!A:A)` | `=ORTALAMA(Veri!A:A)` |
    | Ortanca | `=MEDIAN(Veri!A:A)` | `=ORTANCA(Veri!A:A)` |
    | Standart sapma | `=STDEV.S(Veri!A:A)` | `=STDSAPMA.S(Veri!A:A)` |
    | %95 GA yarı genişliği | `=CONFIDENCE.T(0.05;B5;B2)` | `=GÜVENİRLİK.T(0,05;B5;B2)` |
    | Welch t-testi p değeri | `=T.TEST(Veri!A:A;Veri!B:B;2;3)` | `=T.TEST(Veri!A:A;Veri!B:B;2;3)` |

    `T.TEST` fonksiyonundaki `2` çift yönlü testi, `3` ise varyansların eşit olmadığını varsayan **Welch** testini seçer. Ayrıntılı çıktı için **Veri > Veri Çözümleme > t-Testi: Eşit Olmayan Varyanslı İki Örnek** aracını da kullanabilirsiniz (Çözümleme Araç Paketi eklentisi etkinleştirilmelidir). Excel ve Türkçe Excel'de bağımsız değişken ayırıcısı genellikle noktalı virgüldür (`;`).

    Çalışma kitabını yeniden üreten betik:

    ```python
    --8<-- "ornekler/bva107/excel/excel_dosyasi_olustur.py"
    ```

=== "SPSS"

    **Menüden:** *Analyze > Compare Means > Independent-Samples T Test* (Türkçe arayüzde *Analiz > Ortalamaları Karşılaştır > Bağımsız Örneklemler T Testi*). `tutar` değişkenini test değişkenine, `kanal_kod`'u gruplama değişkenine taşıyın. *Define Groups* ile 1 ve 2 değerlerini girin.

    **Aynı işlemin sözdizimi (syntax)**: Bu dosya ücretsiz ve SPSS uyumlu **GNU PSPP** ile otomatik olarak test edildi.

    ```spss
    --8<-- "ornekler/bva107/spss/kanal_sepet_testi.sps"
    ```

=== "Python (SciPy)"

    ```python
    --8<-- "ornekler/bva107/python/kanal_sepet_testi.py"
    ```

**Sonuç** (Python ve SPSS/PSPP birebir aynı değerleri verdi):

| | n | Ortalama (TL) | Ortanca (TL) | Std. sapma | %95 güven aralığı |
|---|---:|---:|---:|---:|---|
| Mobil | 2.982 | 2.525,09 | 1.579,03 | 2.823,62 | 2.423,70 – 2.626,47 |
| Web | 1.794 | 2.657,48 | 1.587,84 | 3.063,89 | 2.515,61 – 2.799,36 |

- **Welch t-testi:** t = −1,49; sd = 3.537,8; **p = 0,137**
- **Etki büyüklüğü:** Cohen d = −0,045 (çok küçük)
- **Mann-Whitney U:** U = 2.640.982; **p = 0,463**

!!! success "Yorum"
    α = 0,05 düzeyinde **H0 reddedilemez**. Veriler, iki kanalın ortalama sepet tutarının farklı olduğunu göstermiyor. Güven aralıkları da büyük ölçüde örtüşüyor. Etki büyüklüğü de pratikte önemsiz düzeyde. Pazarlama ekibine önerimiz: "Mobil için ayrı sepet kampanyasının **bu gerekçesi** veriyle desteklenmiyor."

    Dikkat: "H0 reddedilemez" ifadesi "iki kanal kesinlikle aynıdır" anlamına gelmez. Yalnızca fark olduğuna dair yeterli kanıt bulunamamıştır.

??? tip "Kendiniz deneyin"
    1. Sepet tutarı çok çarpık (çarpıklık ≈ 2,6). Logaritmasını alıp testi tekrarlayın. Sonuç değişiyor mu?
    2. Kanala göre **iade oranlarını** ki-kare testiyle karşılaştırın (`scipy.stats.chi2_contingency`, SPSS'te *Crosstabs*, Excel'de `CHISQ.TEST`).
    3. Kasım ayını diğer aylarla karşılaştırın. Kampanya döneminde sepet tutarı farklı mı?

??? info "Neden bu üç araç?"

    - **Excel:** İş dünyasında istatistiğin en çok yapıldığı yer. Her analistin hızlı kontrol için bilmesi gereken araç.
    - **SPSS:** Programın ders içeriğinde ileri istatistiksel analiz için SPSS yer alıyor. Kamu, sağlık, eğitim ve pazar araştırması kuruluşlarında ve akademide Türkiye'de çok yaygındır. Ücretsiz alternatifleri **jamovi**, **JASP** ve **GNU PSPP**'dir.
    - **Python (SciPy, statsmodels):** Analizi otomatikleştirmek, büyük veriyle çalışmak ve makine öğrenmesine geçmek için. R da aynı işi aynı güçte yapar: `t.test(tutar ~ kanal, data = df)`.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Deney platformları:** Büyük şirketler A/B testlerini Optimizely, Statsig, GrowthBook gibi platformlarla sürekli yürütüyor. Bu alanın başvuru kitabı Kohavi, Tang ve Xu'nun (2020) çalışmasıdır.
    - **Bayesçi yaklaşım:** "Varyant B'nin daha iyi olma olasılığı %94" gibi doğrudan yorumlanabilir sonuçlar sunduğu için iş dünyasında yaygınlaşıyor.
    - **Yeniden üretilebilirlik krizi ve ön kayıt:** Bilimde çok sayıda sonucun tekrarlanamaması, analiz planını önceden kaydetmeyi (*pre-registration*) ve etki büyüklüğü raporlamayı standart hâline getirdi.
    - **Yapay zekâ ile istatistik:** Sohbet asistanları testleri saniyeler içinde çalıştırabiliyor. Ancak **hangi testin uygun olduğu, varsayımların sağlanıp sağlanmadığı ve sonucun nasıl yorumlanacağı** analistin sorumluluğunda kalıyor.

## Kariyer araçları

### Kopya kağıdı: hangi test?

| Soru | Veri tipi | Parametrik test | Parametrik olmayan karşılığı |
|---|---|---|---|
| İki grubun ortalaması farklı mı? | Sayısal, bağımsız | Bağımsız örneklem t-testi (Welch) | Mann-Whitney U |
| Aynı kişilerde önce-sonra farkı | Sayısal, eşleştirilmiş | Eşleştirilmiş t-testi | Wilcoxon işaretli sıralar |
| 3+ grubun ortalaması farklı mı? | Sayısal | Tek yönlü ANOVA | Kruskal-Wallis |
| İki kategorik değişken ilişkili mi? | Kategorik | Ki-kare bağımsızlık testi | Fisher kesin testi (küçük örneklem) |
| İki sayısal değişken ilişkili mi? | Sayısal | Pearson korelasyonu | Spearman korelasyonu |
| Bir oran hedeften farklı mı? | İkili (0/1) | Tek örneklem oran testi | Binom testi |

??? question "Mülakat soruları"

    ??? question "Korelasyon nedensellik midir?"
        Hayır. Dondurma satışı ile boğulma vakaları yazın birlikte artar, ama ikisinin ortak nedeni sıcak havadır (karıştırıcı değişken). Nedensellik için kontrollü deney (A/B testi) veya nedensel çıkarım yöntemleri gerekir.

    ??? question "p = 0,03 çıktı. Bu, H1'in %97 olasılıkla doğru olduğu anlamına mı gelir?"
        Hayır. p değeri, H0 doğru olsaydı bu kadar uç bir sonucu görme olasılığıdır. Hipotezin doğru olma olasılığını vermez. Ayrıca etki büyüklüğüne bakmadan "önemli fark" demek yanıltıcıdır. Çok büyük örneklemlerde önemsiz farklar bile anlamlı çıkar.

    ??? question "A/B testinde örneklem büyüklüğünü neden önceden belirleriz?"
        Test sürerken sonuçlara bakıp anlamlı çıkınca durdurmak (*peeking*), yanlış alarm olasılığını ciddi biçimde artırır. Beklenen etki, güç (genellikle %80) ve α'ya göre gereken örneklem önceden hesaplanır.

    ??? question "Ortalama yerine ortancayı ne zaman raporlarsınız?"
        Gelir, sepet tutarı ve bekleme süresi gibi çarpık dağılımlarda ve aykırı değer varken. Bu uygulamada ortalama yaklaşık 2.500 TL iken ortanca yaklaşık 1.580 TL'dir. Bu fark, birkaç büyük siparişin ortalamayı yukarı çektiğini gösterir.

??? note "Ücretsiz eğitim ve sertifika"

    - **OpenIntro Statistics** ve **Introduction to Modern Statistics**: ücretsiz kitaplar ve videolar.
    - **Khan Academy — İstatistik ve Olasılık** (Türkçe altyazılı içerikler mevcuttur).
    - **IBM SPSS** öğrenci lisansları ve IBM'in ücretsiz eğitim içerikleri; ücretsiz alternatif olarak **jamovi** ve **JASP** belgeleri.

??? note "Portfolyo projesi önerisi"

    > **"A/B Testi Raporu":** Ortak veri setinde Premium ve Standart üyelerin sipariş sıklığını karşılaştırın. Hipotezleri yazın, testi üç araçta yapın, etki büyüklüğü ve güven aralığıyla birlikte tek sayfalık yönetici özeti hazırlayın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (11)"

    **Akademik ve ders kitapları**

    - Wasserstein, R. L. ve Lazar, N. A. (2016). The ASA Statement on p-Values: Context, Process, and Purpose. *The American Statistician, 70*(2), 129–133. <https://doi.org/10.1080/00031305.2016.1154108>
    - Diez, D., Çetinkaya-Rundel, M. ve Barr, C. D. (2019). *OpenIntro Statistics* (4. baskı). Ücretsiz: <https://www.openintro.org/book/os/>
    - Çetinkaya-Rundel, M. ve Hardin, J. (2024). *Introduction to Modern Statistics* (2. baskı). OpenIntro. Ücretsiz: <https://www.openintro.org/book/ims/>
    - Bruce, P., Bruce, A. ve Gedeck, P. (2020). *Practical Statistics for Data Scientists* (2. baskı). O'Reilly.
    - Kohavi, R., Tang, D. ve Xu, Y. (2020). *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing*. Cambridge University Press.
    - Field, A. (2024). *Discovering Statistics Using IBM SPSS Statistics* (6. baskı). SAGE.

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - SciPy. *Statistical functions (scipy.stats)*. <https://docs.scipy.org/doc/scipy/reference/stats.html>
    - Microsoft. *T.TEST fonksiyonu*. <https://support.microsoft.com/en-us/office/t-test-function-d4e08ec3-c545-485f-962e-276f7cbed055>
    - IBM. *SPSS Statistics belgeleri*. <https://www.ibm.com/docs/en/spss-statistics>
    - GNU PSPP. *Kullanım kılavuzu*. <https://www.gnu.org/software/pspp/manual/>

    **Uygulayıcı deneyimi**

    - Gelman, A., Hill, J. ve Vehtari, A. (2020). *Regression and Other Stories*. Cambridge University Press. Örnekler ve kitabın ücretsiz sürümüne bağlantı: <https://avehtari.github.io/ROS-Examples/>
