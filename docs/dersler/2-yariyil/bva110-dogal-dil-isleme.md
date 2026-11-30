---
title: BVA110 Doğal Dil İşleme
description: Metin ön işleme, Türkçenin eklemeli yapısı, TF-IDF, gömmeler, transformer ve büyük dil modelleri; aynı duygu analizi scikit-learn, Hugging Face ve LLM ile.
---

# BVA110 · Doğal Dil İşleme

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">2. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>scikit-learn (TF-IDF) · Hugging Face Transformers (BERTurk) · Büyük dil modeli (OpenAI uyumlu API / Ollama)</span></div>

- Bilgisayar dili sayılara çevirir; Türkçenin eklemeli yapısı işi zorlaştırır.
- **Uygulama:** Türkçe yorumlarda duygu analizi TF-IDF, BERTurk ve büyük dil modeliyle.
- Doğal dil işlemenin üç kuşağını aynı görevde karşılaştır.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ4, PÇ11 · ardından PÇ15</p>
</div>

## Ders neyi öğretir?

**Doğal dil işleme** (*Natural Language Processing, NLP*), insan dilini anlayan ve üreten bilgisayar sistemleridir. Alan üç kuşakta gelişti:

| Kuşak | Fikir | Örnek yöntem | Artı / eksi |
|---|---|---|---|
| **1. Sayım tabanlı** | Metni kelime sayılarına çevir | Kelime torbası, TF-IDF + lojistik regresyon | Hızlı ve açıklanabilir · bağlamı anlamaz |
| **2. Gömmeler ve transformer** | Kelimeleri anlamı taşıyan vektörlere çevir, bağlamı modelle | fastText, BERT, BERTurk ince ayarı | Çok başarılı · etiketli veri ve GPU ister |
| **3. Büyük dil modelleri (LLM)** | Talimatla (prompt) her görevi yap | GPT, Gemini, Claude, Llama, Qwen | Eğitim verisi gerekmez · maliyet, gizlilik ve tutarlılık sorunları |

??? info "Devamını oku"

    2017'de tanıtılan **transformer** mimarisi (Vaswani ve diğ., 2017) ve onun üzerine kurulan **BERT** (Devlin ve diğ., 2019), DDİ'yi ikinci kuşaktan bugünkü büyük dil modellerine taşıyan kırılma noktalarıdır.

??? info "Metin ön işleme adımları"

    1. **Normalleştirme:** küçük harfe çevirme (Türkçe "I/ı – İ/i" kuralına dikkat!), noktalama, emoji ve URL temizliği.
    2. **Belirteçlere ayırma** (*tokenization*): metni kelime veya alt kelime parçalarına bölme.
    3. **Durak kelimeler** (*stopwords*): "ve, ile, bu" gibi az bilgi taşıyan kelimeleri çıkarma (duygu analizinde "değil" gibi kelimeler **çıkarılmamalıdır**!).
    4. **Kök / gövde bulma** (*stemming / lemmatization*): "beğenmedim → beğen".

??? info "Türkçenin zorlukları"

    Türkçe **eklemeli** (*agglutinative*) bir dildir: "beğen-e-me-dik-ler-imiz-den" gibi tek kelime bir cümle kadar anlam taşıyabilir. Bu yüzden İngilizce için geliştirilmiş yöntemler doğrudan uygulanamaz. Çözümler:

    - **Karakter n-gramları:** "beğen", "eğen", "ğeni" gibi parçalar farklı ekli hâlleri ortak paydada buluşturur (bu sayfadaki klasik örnekte kullanıldı).
    - **Biçimbilimsel çözümleyiciler:** Zemberek (Java) ve Python'daki Zeyrek gibi araçlar kelimeyi kök ve eklerine ayırır.
    - **Alt kelime belirteçleri:** BERTurk gibi modeller kelimeleri sık görülen parçalara böler (WordPiece/BPE). Bu yöntem eklemeli dillerde başarılıdır (Oflazer ve Saraçlar, 2018; Schweter, 2020).

## Sektörde nerede kullanılır?

??? example "Sektörlerden 7 örnek"

    | Sektör | Uygulama | DDİ görevi |
    |---|---|---|
    | E-ticaret | Ürün yorumlarından memnuniyet takibi | Duygu analizi, konu çıkarımı |
    | Bankacılık | Müşteri şikâyetlerini ilgili birime yönlendirme | Metin sınıflandırma |
    | Hukuk | Sözleşmede kritik maddeleri bulma | Bilgi çıkarımı, özetleme |
    | Sağlık | Epikriz raporlarından tanı kodu çıkarma | Varlık tanıma (NER) |
    | Kamu | CİMER başvurularının sınıflandırılması | Metin sınıflandırma |
    | Medya | Haber özetleme ve kategori etiketleme | Özetleme, sınıflandırma |
    | Çağrı merkezi | Konuşma kayıtlarından müşteri niyeti | Konuşma tanıma + niyet sınıflandırma |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Belirteç | Token | Metnin işlenen en küçük parçası |
    | Kelime torbası | Bag of words | Sıra bilgisi olmadan kelime sayıları |
    | TF-IDF | Term frequency–inverse document frequency | Kelimenin belgedeki önemini ölçen ağırlık |
    | n-gram | n-gram | Ardışık n kelime ya da karakter |
    | Gömme | Embedding | Kelimenin veya metnin anlam vektörü |
    | Dikkat mekanizması | Attention | Modelin cümlenin ilgili kısmına odaklanması |
    | Önceden eğitme / ince ayar | Pre-training / fine-tuning | Genel dil öğrenimi / göreve özel eğitim |
    | Varlık tanıma | Named Entity Recognition (NER) | Kişi, kurum, yer adlarını bulma |
    | Sıfır / az atışlı öğrenme | Zero-shot / few-shot | Hiç / birkaç örnekle görev yapma |
    | İstem | Prompt | Dil modeline verilen talimat |
    | Halüsinasyon | Hallucination | Modelin gerçek olmayan bilgi üretmesi |
    | Erişim destekli üretim | Retrieval-Augmented Generation (RAG) | Modelin yanıt üretmeden önce belge araması |

## Uygulama: aynı problem, üç yaklaşım

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva110_hugging_face_bert_ince_ayar.ipynb) Python örneğini tarayıcıda çalıştırın: [`hugging_face_bert_ince_ayar`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva110_hugging_face_bert_ince_ayar.ipynb) · [`scikit_learn_duygu_analizi_tfidf`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva110_scikit_learn_duygu_analizi_tfidf.ipynb)

!!! question "Problem"
    `yorumlar.csv` dosyasında 3.000 Türkçe ürün yorumu ve duygu etiketi (olumlu / nötr / olumsuz) var. Yorumların bir kısmı **karışık duygu** içerir: "Kargo hızlıydı ama ürün kalitesiz". Bu nedenle görev göründüğünden zordur.

    Verinin %20'sini (600 yorum) test için ayırın ve üç yaklaşımı **aynı test kümesinde** karşılaştırın. Değerlendirmede makro F1 ölçütünü kullanın; bu ölçüt az sayıda olan "olumsuz" sınıfını da eşit önemser.

=== "scikit-learn (TF-IDF)"

    ```python
    --8<-- "ornekler/bva110/scikit_learn/duygu_analizi_tfidf.py"
    ```

=== "Hugging Face (BERTurk ince ayarı)"

    [Google Colab](https://colab.research.google.com)'da *Çalışma zamanı > Çalışma zamanı türünü değiştir > GPU* seçerek ücretsiz çalıştırabilirsiniz (yaklaşık 5–10 dakika).

    ```python
    --8<-- "ornekler/bva110/hugging_face/bert_ince_ayar.py"
    ```

=== "Büyük dil modeli (sıfır/az atış)"

    ```python
    --8<-- "ornekler/bva110/llm/sifir_atis_siniflandirma.py"
    ```

**Sonuçlar**

| Yaklaşım | Doğruluk | Makro F1 | Eğitim verisi | Donanım | Durum |
|---|---:|---:|---|---|---|
| TF-IDF + lojistik regresyon | 0,877 | 0,850 | 2.400 etiketli yorum | Dizüstü, saniyeler | Bu rehberde test edildi |
| BERTurk ince ayarı | — | — | 2.400 etiketli yorum | GPU önerilir, dakikalar | Model indirmesi gerektiği için Colab'da çalıştırın |
| LLM sıfır/az atış | — | — | 2 örnek | API veya yerel model | API/yerel model gerektirir |

TF-IDF modelinin ayrıntılı sonucu (test kümesi, 600 yorum):

```text
              precision    recall  f1-score   support
        nötr      0.829     0.928     0.875       125
      olumlu      0.962     0.860     0.908       386
     olumsuz      0.678     0.876     0.765        89
    accuracy                          0.877       600
   macro avg      0.823     0.888     0.850       600
```

!!! note "Sonuçları tamamlayın"
    Bu rehberin hazırlandığı ortamın internet erişimi kısıtlı olduğu için BERTurk modeli indirilemedi ve LLM sunucusuna bağlanılamadı. Kodlar söz dizimi açısından denetlendi. İki yaklaşımı Colab'da veya Ollama ile çalıştırıp tablodaki boşlukları kendi sonuçlarınızla doldurmak, bu dersin önerilen ödevidir.

!!! info "Hangi yaklaşımı ne zaman seçmeli?"
    - **Etiketli veri var, hız ve maliyet önemli, açıklanabilirlik gerekli:** TF-IDF + doğrusal model. Güçlü bir başlangıç noktası ve kıyas modelidir.
    - **Etiketli veri var, en yüksek başarı isteniyor:** BERTurk gibi Türkçe transformer modellerinin ince ayarı.
    - **Etiketli veri yok veya görev sık değişiyor:** LLM ile sıfır/az atış. Dikkat edilmesi gerekenler: çağrı başına maliyet, yanıt tutarlılığı ve kişisel verinin dışarı gönderilmemesi (KVKK). Yerel model (Ollama) bu riski azaltır.

??? info "Neden bu üç araç?"

    Bu üçlü, sektörde aynı anda kullanılan **üç kuşağı** temsil eder. scikit-learn, Python'da klasik metin sınıflandırmanın standardıdır. **Hugging Face** ise açık transformer modellerinin dünyadaki merkezi deposudur ve BERTurk dahil binlerce Türkçe model barındırır. **OpenAI uyumlu API** biçimi, OpenAI'ın yanı sıra yerel Ollama sunucusu ve pek çok bulut sağlayıcısı tarafından desteklendiği için tek kodla farklı LLM'leri denemeyi sağlar.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **LLM'ler DDİ'nin varsayılan aracı oldu:** Sınıflandırma, özetleme ve bilgi çıkarımı görevlerinin çoğu artık önce bir istemle deneniyor. Klasik ve ince ayarlı modeller ise maliyet, hız ve gizlilik gerektiren yüksek hacimli işlerde kullanılıyor.
    - **RAG ve vektör veritabanları:** Kurumlar dil modellerini kendi belgeleriyle "konuşturmak" için belge parçalarını gömmelere çevirip vektör veritabanlarında arıyor ([BVA118](bva118-uretken-yapay-zekalar.md)).
    - **Küçük ve açık modeller:** Llama, Qwen, Gemma ve Mistral gibi açık ağırlıklı modeller dizüstü bilgisayarda bile çalışabiliyor. Bu, kişisel veriyi kurum dışına çıkarmadan DDİ yapmayı mümkün kılıyor.
    - **Türkçe modeller ve veri setleri:** Türkçe için açık veri setleri ve modeller artıyor. Türkçe dil kaynaklarını derleyen çalışmalar (Altinok, 2023) ve Türkçe büyük dil modeli girişimleri bu eğilimin örnekleri.
    - **Değerlendirme zorlaştı:** LLM çıktılarını ölçmek için insan değerlendirmesi, "LLM'i hakem olarak kullanma" ve görev bazlı test kümeleri birlikte kullanılıyor.

## Kariyer araçları

### Kopya kağıdı: DDİ araç kutusu

| İş | Python aracı |
|---|---|
| Klasik sınıflandırma | `scikit-learn` (`TfidfVectorizer`, `LogisticRegression`) |
| Hazır Türkçe modeller | Hugging Face `transformers` (`pipeline("sentiment-analysis", model=...)`) |
| Türkçe biçimbilim | Zemberek (Java), Zeyrek (Python) |
| Endüstriyel DDİ boru hattı | spaCy |
| Metin gömmeleri | `sentence-transformers` |
| LLM ile çalışma | `openai` (uyumlu API'ler), `ollama`, sağlayıcı SDK'ları |
| Vektör arama | FAISS, Chroma, pgvector |

??? question "Mülakat soruları"

    ??? question "Duygu analizinde durak kelimeleri (stopwords) çıkarmak neden tehlikeli olabilir?"
        Hazır durak kelime listeleri "değil, hiç, ama" gibi kelimeleri içerebilir. Oysa "güzel değil" ifadesinde anlamı tersine çeviren kelime "değil"dir. Durak kelime temizliği göreve göre yapılmalı ve sonucu etkileyip etkilemediği test edilmelidir.

    ??? question "TF-IDF ile gömme (embedding) arasındaki fark nedir?"
        TF-IDF her kelimeye ayrı bir boyut verir; "harika" ile "mükemmel" kelimelerinin benzer olduğunu bilmez. Gömmeler ise anlamca yakın kelimeleri vektör uzayında birbirine yakın konumlandırır. Bu yüzden eş anlamlıları ve bağlamı daha iyi yakalar.

    ??? question "Bir şirketin müşteri yorumlarını bulut tabanlı bir LLM'e göndermeden önce neyi kontrol edersiniz?"
        Metinlerde kişisel veri (ad, telefon, adres, sipariş no) olup olmadığını ve bunların anonimleştirilip anonimleştirilmediğini kontrol ederim. Sağlayıcının veri işleme ve saklama politikasını, verinin yurt dışına aktarımına ilişkin KVKK yükümlülüklerini ve şirket politikasını incelerim. Gerekirse yerel/açık model kullanmayı öneririm.

??? note "Ücretsiz eğitim"

    - **Hugging Face LLM Course** (eski adıyla NLP Course): <https://huggingface.co/learn>
    - **Jurafsky ve Martin — Speech and Language Processing** (3. baskı taslağı, ücretsiz).
    - **Kaggle Learn — Natural Language Processing**.

??? note "Portfolyo projesi önerisi"

    > **"Yorumlardan Şikâyet Konuları":** Olumsuz yorumları gömmelerle vektörlere çevirip kümeleyin. Her kümeyi bir LLM'e özetletin ve şikâyet konularını ("kargo gecikmesi", "beden uyumsuzluğu") çıkarın. Sonuçları konu × ay tablosuna dönüştürüp yönetime sunulacak bir panoya ekleyin.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (14)"

    **Akademik**

    - Vaswani, A. ve diğ. (2017). Attention Is All You Need. *NeurIPS 30*. <https://arxiv.org/abs/1706.03762>
    - Devlin, J., Chang, M.-W., Lee, K. ve Toutanova, K. (2019). BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. *NAACL-HLT 2019*. <https://doi.org/10.18653/v1/N19-1423>
    - Bojanowski, P., Grave, E., Joulin, A. ve Mikolov, T. (2017). Enriching Word Vectors with Subword Information. *TACL, 5*, 135–146. <https://doi.org/10.1162/tacl_a_00051>
    - Oflazer, K. ve Saraçlar, M. (Ed.) (2018). *Turkish Natural Language Processing*. Springer. <https://doi.org/10.1007/978-3-319-90165-7>
    - Schweter, S. (2020). *BERTurk – BERT models for Turkish*. Zenodo. <https://doi.org/10.5281/zenodo.3770924>
    - Çöltekin, Ç., Doğruöz, A. S. ve Çetinoğlu, Ö. (2023). Resources for Turkish natural language processing: A critical survey. *Language Resources and Evaluation, 57*, 449–488. <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9417072/>
    - Altinok, D. (2023). A Diverse Set of Freely Available Linguistic Resources for Turkish. *ACL 2023*. <https://aclanthology.org/2023.acl-long.768/>
    - Jurafsky, D. ve Martin, J. H. (2025). *Speech and Language Processing* (3. baskı taslağı). Ücretsiz: <https://web.stanford.edu/~jurafsky/slp3/>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - scikit-learn. *Working With Text Data*. <https://scikit-learn.org/stable/tutorial/text_analytics/working_with_text_data.html>
    - Hugging Face. *Transformers belgeleri*. <https://huggingface.co/docs/transformers>
    - Hugging Face. *dbmdz/bert-base-turkish-cased* model kartı. <https://huggingface.co/dbmdz/bert-base-turkish-cased>
    - Ollama. *OpenAI uyumluluğu*. <https://github.com/ollama/ollama/blob/main/docs/openai.md>

    **Uygulayıcı deneyimi**

    - Tunstall, L., von Werra, L. ve Wolf, T. (2022). *Natural Language Processing with Transformers* (gözden geçirilmiş baskı). O'Reilly.
    - Alammar, J. ve Grootendorst, M. (2024). *Hands-On Large Language Models*. O'Reilly.
