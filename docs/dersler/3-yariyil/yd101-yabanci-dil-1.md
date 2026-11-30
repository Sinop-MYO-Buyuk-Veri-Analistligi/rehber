---
title: YD101 Yabancı Dil-I (Veri Profesyonelleri için İngilizce)
description: Teknik doküman okuma, iş e-postası, grafik anlatma ve mülakat İngilizcesi; aynı çeviri görevi DeepL, Google Çeviri ve yapay zekâ asistanıyla.
---

# YD101 · Yabancı Dil-I: Veri Profesyonelleri için İngilizce

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Zorunlu</span><span>2 AKTS</span><span>DeepL · Google Çeviri · Yapay zekâ asistanı (ChatGPT / Gemini / Claude)</span></div>

- Veri alanında İngilizce günlük çalışma dilidir.
- **Uygulama:** aynı rapor paragrafı DeepL, Google Çeviri ve yapay zekâ asistanıyla.
- Teknik metin okuma stratejisi, hazır kalıplar ve 80 terimlik sözlük.

</div>

## Ders neyi öğretir? Veri analistinin İngilizcesi

Veri alanında İngilizce bir "ek beceri" değil, **günlük çalışma dilidir**:

| Durum | Ne kadar İngilizce gerekir? |
|---|---|
| Hata mesajı okumak (`FileNotFoundError: No such file or directory`) | Her gün |
| Resmî dokümantasyon (pandas, Power BI, SQL) | Her gün |
| Stack Overflow, GitHub sorunları, forumlar | Her gün |
| Yeni araç ve trend takibi (bloglar, videolar) | Haftalık |
| Uluslararası şirkette e-posta ve toplantı | Şirkete göre |
| Mülakatlar (özellikle uluslararası ve uzaktan işler) | Başvuruya göre |

??? info "Gerçekçi hedef: B1 okuma, A2–B1 yazma"

    Avrupa Ortak Dil Çerçevesi'ne (CEFR) göre **B1** düzeyinde bir kişi, alışık olduğu konulardaki net metinlerin ana fikirlerini anlar ve basit bağlantılı metinler yazabilir (Council of Europe, 2020). Teknik dokümantasyonun büyük kısmı kısa, kalıplaşmış ve tekrarlı bir dil kullandığı için **B1 okuma düzeyi** veri analistinin işini görmesi için güçlü bir başlangıçtır.

??? info "Teknik metin okuma stratejisi (5 adım)"

    1. **Başlıkları ve kod örneklerini tarayın** (skimming): Sayfa ne anlatıyor?
    2. **Aradığınızı bulun** (scanning): Parametre adı, hata kodu.
    3. **Kalıpları tanıyın:** *Returns* (döndürür), *Parameters* (parametreler), *Raises* (fırlatır), *Deprecated* (kullanımdan kalkacak), *Optional* (isteğe bağlı), *Default* (varsayılan).
    4. **Örneği çalıştırın:** Kod örneği çoğu zaman açıklamadan daha anlaşılırdır.
    5. **Bilmediğiniz kelimeyi sözlüğe ekleyin:** Aşağıdaki kelime kartı betiği bunu otomatikleştirir.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 5 örnek"

    | Ortam | İngilizce kullanımı |
    |---|---|
    | Uluslararası şirketler ve Türkiye'deki global ofisler | Toplantı, e-posta, sunum |
    | Uzaktan çalışma (yurt dışı işverenler) | Mülakat, yazılı iletişim, iş takibi |
    | Yerli şirketler | Dokümantasyon, yazılım arayüzleri, eğitim içerikleri |
    | Kamu ve akademi | YDS/YÖKDİL puanı gerektiren kadro ve programlar |
    | Açık kaynak topluluğu | GitHub'da sorun bildirme, katkı yapma |

## Veri sözlüğü (TR–EN)

??? abstract "Sözlüğü aç (20 terim)"

    Depoda, iş hayatında en sık karşılaşılan **80 veri terimi** basit İngilizce örnek cümleleriyle birlikte yer alır: [`ornekler/yd101/veri_sozlugu_tr_en.csv`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/ornekler/yd101/veri_sozlugu_tr_en.csv). Bir seçki (tablodaki bazı satırlar birden fazla terimi bir arada gösterir):

    | English | Türkçe | Example sentence |
    |---|---|---|
    | data / dataset | veri / veri seti | This dataset has 11000 rows. |
    | missing value | eksik değer | We replaced missing values with the median. |
    | duplicate | kopya kayıt | We removed 20 duplicate rows. |
    | outlier | aykırı değer | An age of 140 is an outlier. |
    | average (mean) / median | ortalama / ortanca | The median is lower than the mean. |
    | rate / percentage | oran / yüzde | The churn rate increased in January. |
    | increase / decrease | artış / düşüş | Sales increased by 73 percent. |
    | trend / seasonality | eğilim / mevsimsellik | There is strong seasonality in November. |
    | forecast / prediction | tahmin | Our forecast for March is 1.6 million TL. |
    | churn | müşteri kaybı | Churn is high in the marketplace channel. |
    | revenue / profit / margin | ciro / kâr / marj | The gross margin is 36.6 percent. |
    | return (refund) | iade | Clothing has the highest return rate. |
    | insight / recommendation | içgörü / öneri | The key insight is about product mix. |
    | assumption / limitation | varsayım / sınırlılık | We made two assumptions. |
    | significant | anlamlı (istatistiksel) | The difference is not significant. |
    | feature / model / accuracy | özellik / model / doğruluk | Recency is the most important feature. |
    | query / join / filter | sorgu / birleştirme / filtre | We join the orders and customers tables. |
    | personal data / consent | kişisel veri / açık rıza | Do not share personal data. |
    | deadline / stakeholder | son teslim / paydaş | The deadline is next Monday. |
    | bug / issue / update | hata / kayıt / güncelleme | There is a bug in the script. |

    !!! warning "Sayı ve birim tuzakları"
        - Türkçede **ondalık ayırıcı virgül, binlik ayırıcı noktadır** (1.990,50). İngilizcede tam tersidir (**1,990.50**).
        - **milyar = billion**, **trilyon = trillion**. "Billion" kelimesini "bilyon" diye çevirmeyin.
        - Yüzde işareti İngilizcede sayıdan **sonra** gelir: %40 → **40%**.
        - **Yanıltıcı benzerler** (false friends): *actual* = gerçek (aktüel değil), *eventually* = sonunda (bu arada değil), *sensible* = mantıklı (hassas değil).

## Uygulama: aynı paragraf, üç çeviri aracı

!!! question "Görev"
    [BVA201](bva201-uygulamali-veri-analizi.md)'deki yönetici özetinden alınan aşağıdaki paragrafı İngilizceye çevirin. Çevirinin bölgesel müdüre gönderilecek bir e-postada kullanılacağını varsayın.

    > *2025 yılında net ciro 13,9 milyon TL'ye ulaştı. Elektronik kategorisi cironun %40'ını sağlarken brüt kârın yalnızca %28'ini oluşturdu. Giyimde marj yüksek olsa da iade oranı kâr üzerinde baskı yaratıyor. Önerimiz, elektronikte aksesuar satışını artırmak ve giyimde iadeleri azaltmaya yönelik bir pilot başlatmaktır.*

=== "DeepL"

    1. <https://www.deepl.com/translator> adresinde kaynak dili **Türkçe**, hedef dili **İngilizce (Amerikan veya İngiliz)** seçin.
    2. Paragrafı yapıştırın. Çevirideki bir kelimeye tıklayarak **alternatifleri** görün. Örneğin "brüt kâr" için *gross profit* ifadesinin seçildiğinden emin olun.
    3. Varsa **resmî/samimi ton** seçeneğini resmî yapın.
    4. **DeepL Write** ile İngilizce metnin akıcılığını ayrıca iyileştirebilirsiniz.

=== "Google Çeviri"

    1. <https://translate.google.com> adresine paragrafı yapıştırın.
    2. Sonucu kopyalayıp **ters çeviri** (*back-translation*) yapın: İngilizce metni yeniden Türkçeye çevirin. Anlam kaydıysa orijinal Türkçe cümleyi sadeleştirip tekrar deneyin.
    3. Belge çevirisi (`.docx`, `.pdf`) ve kamera ile anlık çeviri özellikleri saha işlerinde pratiktir.

=== "Yapay zekâ asistanı"

    ChatGPT, Gemini veya Claude'a çeviriyi **bağlam ve kurallarla** birlikte isteyin:

    ```text
    Aşağıdaki Türkçe paragrafı, bölgesel satış müdürüne gidecek resmî bir iş e-postası
    için İngilizceye çevir.
    Kurallar:
    - Sayıları İngilizce biçimde yaz (13,9 milyon -> 13.9 million; %40 -> 40%).
    - Finans terimlerini doğru kullan (brüt kâr = gross profit, iade oranı = return rate).
    - Cümleleri kısa ve sade tut (B1 düzeyinde okunabilir).
    - Çevirinin altına, emin olmadığın terimleri ve alternatiflerini liste hâlinde yaz.

    Paragraf: <paragrafı buraya yapıştırın>
    ```

    Asistandan ayrıca bir **konu satırı** ve kısa bir **kapanış cümlesi** isteyerek e-postayı tamamlayabilirsiniz. Kişisel veya gizli şirket verisi içeren metinleri halka açık asistanlara yapıştırmayın ([BVA118](../2-yariyil/bva118-uretken-yapay-zekalar.md)).

**Örnek model çeviri** (değerlendirmede referans olarak kullanılabilir):

> In 2025, net revenue reached **13.9 million TL**. The electronics category generated **40%** of revenue but only **28%** of gross profit. Although clothing has a high margin, its return rate puts pressure on profit. We recommend increasing accessory sales in electronics and starting a pilot to reduce returns in clothing.

**Değerlendirme ölçütleri** (her biri 1–5 puan):

| Ölçüt | Kontrol sorusu |
|---|---|
| Anlam | Ters çeviride aynı anlam korunuyor mu? |
| Sayılar | 13.9 million, 40%, 28% doğru mu? |
| Terimler | *gross profit*, *return rate*, *margin* kullanılmış mı? |
| Akıcılık | Bir anadil konuşucusuna doğal geliyor mu? |
| Ton | İş e-postasına uygun ve resmî mi? |

!!! info "Araçlar yardımcıdır, sorumluluk sizindir"
    Makine çevirisinin kalitesi son yıllarda büyük ölçüde arttı. Uluslararası çeviri yarışmalarında büyük dil modelleri en başarılı sistemler arasında yer alıyor (Kocmi ve diğ., 2024). Yine de **sayıları, terimleri ve tonu kontrol etmek** göndericinin sorumluluğudur. Mülakatlarda ve toplantılarda ise araç kullanılamaz. Bu yüzden temel İngilizce becerisini geliştirmek hâlâ en sağlam yatırımdır.

??? info "Neden bu üç araç?"

    - **DeepL:** İş ve resmî metinlerde akıcı çevirisiyle tanınır. Kelimeye tıklayarak alternatifleri görme ve DeepL Write ile İngilizce metni düzeltme özellikleri yazma pratiğine uygundur.
    - **Google Çeviri:** En yaygın kullanılan ücretsiz çeviri aracıdır. Belge, kamera ve konuşma çevirisi sahada pratiktir. Ters çeviri kontrolü için hızlıdır.
    - **Yapay zekâ asistanı:** Bağlamı, tonu ve terim kurallarını istemle belirleyebilirsiniz. Belirsiz terimleri açıklamasını da isteyebilirsiniz. WMT24 değerlendirmesinde büyük dil modeli tabanlı sistemler en başarılılar arasında yer aldı (Kocmi ve diğ., 2024).

    Üç araç farklı hatalar yapabildiği için aynı metni ikisiyle çevirip karşılaştırmak, hatayı yakalamanın en pratik yoludur.

??? info "Kelime kartı üretici (Anki / Quizlet)"

    **Aralıklı tekrar** (*spaced repetition*), kelime öğrenmenin araştırmayla desteklenen en etkili yöntemlerinden biridir: aynı çalışma süresi tek oturuma yığılmak yerine günlere yayıldığında bilgi daha uzun süre akılda kalır (Kang, 2016). Aşağıdaki betik, veri sözlüğünü ücretsiz **Anki** ve **Quizlet** uygulamalarına aktarılabilir kartlara çevirir:

    ```python
    --8<-- "ornekler/yd101/anki_kartlari_uret.py"
    ```

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Yapay zekâ ile dil öğrenme:** Konuşma pratiği yapan asistanlar ve anında geri bildirim veren yazma araçları yaygınlaştı. Kendi seviyenize uygun sohbet istemek (*"Talk to me in simple B1 English about data analysis"*) etkili bir pratik yöntemidir.
    - **Anlık çeviri:** Toplantı platformlarında canlı altyazı ve çeviri yaygınlaşıyor. Ancak teknik terimlerde hata oranı hâlâ önemli.
    - **Uzaktan ve uluslararası iş:** Veri alanında yurt dışı şirketlere uzaktan çalışma imkânı arttı. Bu işlerde yazılı İngilizce ve mülakat becerisi belirleyici.
    - **Belgeler hâlâ İngilizce:** Yeni araçların dokümantasyonu ve topluluk içerikleri ilk olarak İngilizce yayımlanıyor. Türkçe kaynaklar artsa da güncel bilgi için İngilizce okuma şart.

## Kariyer araçları

### Kopya kağıdı: hazır kalıplar

**Grafik anlatmak**

| Durum | Kalıp |
|---|---|
| Artış | *Sales **increased by** 20% **from** January **to** March.* |
| Düşüş | *Orders **dropped sharply** in February.* |
| Zirve | *Revenue **peaked in** November.* |
| Durağan | *The return rate **remained stable at** about 10%.* |
| Karşılaştırma | *Mobile is **twice as large as** the marketplace channel.* |
| Ana mesaj | *The **key takeaway** is that electronics drives revenue, not profit.* |

**E-posta**

```text
Subject: Q4 sales report – key findings

Hi Ayşe,

Please find attached the Q4 sales report. In short:
- Revenue grew by 73% compared to 2024.
- Electronics has the lowest margin (25%).
- We recommend a pilot to reduce returns in clothing.

Could we discuss this in a short meeting on Thursday?

Best regards,
Mehmet
```

**Toplantı ve günlük durum toplantısı (stand-up)**

- *Yesterday I finished the data cleaning. Today I will build the model. I have no blockers.*
- *Could you share the dataset, please?* · *Let me check and get back to you.* · *Sorry, could you repeat that more slowly?*

**Git commit mesajı:** *Add RFM features to churn model* · *Fix date parsing in cleaning script* (emir kipi, kısa ve açık).

??? question "Mülakat soruları (İngilizce)"

    ??? question "Tell me about yourself."
        *I am a graduate of the Big Data Analytics program at Sinop University. I worked with Python, SQL and Power BI in my courses. In my final project, I built a customer churn model and a sales dashboard. I am looking for a junior data analyst role where I can turn data into business decisions.*

    ??? question "Describe a data project you worked on."
        Bir yapı kullanın: **Situation** (durum), **Task** (görev), **Action** (eylem), **Result** (sonuç). *The company wanted to understand why profit was not growing (S). My task was to analyse 2025 sales (T). I cleaned the data, calculated margins by category and channel, and built a dashboard (A). We found that electronics generated 40% of revenue but only 28% of profit, and the team started a pilot for accessory sales (R).*

    ??? question "What is your biggest weakness?"
        *My English speaking is not fluent yet, but I read technical documentation every day and I practise speaking twice a week. I can see clear progress.* Dürüst olun ve geliştirmek için ne yaptığınızı söyleyin.

??? note "Sınavlar ve ücretsiz kaynaklar"

    | Amaç | Sınav / kaynak |
    |---|---|
    | Türkiye'de kamu ve akademi | **YDS**, **YÖKDİL** (ÖSYM), **e-YDS** |
    | Yurt dışı iş ve eğitim | **IELTS**, **TOEFL iBT**, **Duolingo English Test**, **Cambridge** sınavları |
    | Ücretsiz öğrenme | **BBC Learning English**, **British Council LearnEnglish**, **Coursera — English for Career Development** (University of Pennsylvania) |
    | Teknik yazım | **Google Technical Writing** kursları (ücretsiz), **Microsoft Writing Style Guide** |

??? note "Portfolyo önerisi"

    > GitHub'daki her projenizin `README.md` dosyasını **İngilizce** yazın: *What, Why, How to run, Results*. Bu, hem İngilizce yazma pratiğidir hem de uluslararası işverenlerin projelerinizi anlamasını sağlar.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (10)"

    **Akademik ve çerçeve belgeleri**

    - Council of Europe (2020). *Common European Framework of Reference for Languages: Learning, Teaching, Assessment — Companion Volume*. <https://www.coe.int/en/web/common-european-framework-reference-languages>
    - Kocmi, T. ve diğ. (2024). Findings of the WMT24 General Machine Translation Shared Task: The LLM Era Is Here but MT Is Not Solved Yet. *Proceedings of the Ninth Conference on Machine Translation (WMT 2024)*. <https://aclanthology.org/2024.wmt-1.1/>
    - Kocmi, T. ve Federmann, C. (2023). Large Language Models Are State-of-the-Art Evaluators of Translation Quality. *EAMT 2023*, 193–203. <https://aclanthology.org/2023.eamt-1.19/>
    - Kang, S. H. K. (2016). Spaced Repetition Promotes Efficient and Effective Learning: Policy Implications for Instruction. *Policy Insights from the Behavioral and Brain Sciences*, 3(1), 12–19. <https://doi.org/10.1177/2372732215624708>

    **Sektörel kaynaklar ve resmi belgeler**

    - ÖSYM. *YDS ve YÖKDİL sınav bilgileri*. <https://www.osym.gov.tr>
    - Google for Developers. *Technical Writing courses*. <https://developers.google.com/tech-writing>
    - Microsoft. *Microsoft Writing Style Guide*. <https://learn.microsoft.com/en-us/style-guide/welcome/>
    - BBC Learning English. <https://www.bbc.co.uk/learningenglish> · British Council. *LearnEnglish*. <https://learnenglish.britishcouncil.org>
    - Anki. *Anki Manual — Text Files* (dosya başlıkları `#separator`, `#html`; Anki 2.1.54+). <https://docs.ankiweb.net/importing/text-files.html>

    **Uygulayıcı deneyimi**

    - The Turing Way Community (2022). *The Turing Way: A handbook for reproducible, ethical and collaborative research* (iletişim ve dokümantasyon bölümleri). <https://book.the-turing-way.org/>
