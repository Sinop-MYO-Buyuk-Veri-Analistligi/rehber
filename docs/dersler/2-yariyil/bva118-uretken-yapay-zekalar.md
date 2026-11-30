---
title: BVA118 Üretken Yapay Zekâlar
description: Büyük dil modellerinin çalışma mantığı, istem mühendisliği, RAG, halüsinasyon, gizlilik ve düzenleme; aynı analiz görevi ChatGPT, Gemini ve Claude ile.
---

# BVA118 · Üretken Yapay Zekâlar

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">2. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>ChatGPT (OpenAI) · Gemini (Google) · Claude (Anthropic)</span></div>

- Büyük dil modelleri nasıl çalışır, ne zaman yanılır?
- **Uygulama:** aynı analiz görevi ChatGPT, Gemini ve Claude ile.
- İyi istem yazma, RAG ve kişisel veriyi koruma.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ3, PÇ4, PÇ8, PÇ9, PÇ14, PÇ15 · ardından PÇ5, PÇ6, PÇ10, PÇ12, PÇ13</p>
</div>

!!! note "Tarafsızlık notu"
    Bu sayfadaki araç seçimi kullanım verilerine dayanır ve bir ürün tavsiyesi değildir. Rehber, Anthropic'in geliştirdiği bir yapay zekâ asistanı (Claude) yardımıyla hazırlanmıştır. Bu nedenle karşılaştırmalar yalnızca ölçülebilir ve kaynaklı bilgilerle sınırlı tutulmuştur.

## Ders neyi öğretir?

**Üretken yapay zekâ**, eğitildiği verideki örüntülerden **yeni içerik** (metin, görsel, ses, kod) üreten modellerdir. Bugünkü sohbet asistanlarının çekirdeğinde **büyük dil modelleri** (LLM) bulunur.

??? info "Büyük dil modeli nasıl çalışır? (sade anlatım)"

    1. **Ön eğitim:** Model, çok büyük miktarda metin üzerinde "bir sonraki belirteci (kelime parçasını) tahmin etme" görevini öğrenir. Transformer mimarisi (Vaswani ve diğ., 2017) ve ölçeğin büyümesi, modellerin yalnızca birkaç örnekle yeni görevler yapabilmesini sağladı (Brown ve diğ., 2020).
    2. **Talimat ince ayarı ve insan geri bildirimi:** Model, talimatlara uyması ve zararlı içerikten kaçınması için insan geri bildirimiyle pekiştirmeli öğrenme gibi yöntemlerle ayarlanır (Ouyang ve diğ., 2022).
    3. **Çıkarım:** Siz bir istem (*prompt*) yazdığınızda model, olasılıklara göre yanıtı belirteç belirteç üretir.

    !!! warning "Halüsinasyon"
        Model "doğru olanı" değil, "olası görüneni" üretir. Bu yüzden **var olmayan kaynak, yanlış sayı veya uydurma bilgi** üretebilir (Ji ve diğ., 2023). Bir veri analisti için kural basittir: **Modelin ürettiği her sayıyı, kaynağı ve kodu doğrulayın.**

??? info "İyi bir istemin yapısı"

    | Öğe | Örnek |
    |---|---|
    | **Rol** | "Deneyimli bir e-ticaret müşteri deneyimi analistisin." |
    | **Bağlam** | Verinin ne olduğu, kimin için çalışıldığı |
    | **Görev** | Açık, numaralı adımlar |
    | **Kurallar** | "Veride olmayan bilgiyi uydurma", "Emin değilsen söyle" |
    | **Çıktı biçimi** | Madde sayısı, uzunluk, JSON şeması |
    | **Örnekler** (isteğe bağlı) | Az atışlı öğrenme için 1–3 örnek |

??? info "RAG: modeli kendi belgelerinizle konuşturmak"

    Dil modeli şirketinizin iade politikasını bilmez. **Erişim destekli üretim** (RAG) yönteminde önce soruyla ilgili belge parçaları bulunur, sonra bu parçalar isteme eklenerek modelden yalnızca bunlara dayanması istenir (Lewis ve diğ., 2020). Kurumsal yapay zekâ uygulamalarının çoğu bu mimariyi kullanır.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 7 örnek"

    | Sektör | Kullanım | Dikkat edilmesi gereken |
    |---|---|---|
    | Müşteri hizmetleri | Belgelere dayalı yanıt asistanları (RAG) | Yanlış bilgi, kişisel veri |
    | Pazarlama | Kampanya metni, ürün açıklaması, görsel taslak | Marka dili, telif hakkı |
    | Veri analitiği | SQL/Python kodu üretme, rapor özetleme, yorum analizi | Sonuç doğrulama |
    | Yazılım | Kod yazma, test üretme, kod inceleme | Güvenlik açıkları, lisans |
    | Hukuk ve finans | Belge özetleme, sözleşme maddesi bulma | Gizlilik, sorumluluk |
    | Eğitim | Kişiselleştirilmiş alıştırma ve açıklama | Akademik dürüstlük |
    | Kamu | Başvuru sınıflandırma, mevzuat araması | Şeffaflık, hesap verebilirlik |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (13 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Büyük dil modeli | Large Language Model (LLM) | Dev metin verisiyle eğitilmiş dil modeli |
    | Belirteç | Token | Modelin işlediği metin parçası; fiyatlandırma birimidir |
    | Bağlam penceresi | Context window | Modelin bir seferde dikkate alabildiği metin uzunluğu |
    | İstem / sistem istemi | Prompt / system prompt | Kullanıcı talimatı / modelin genel davranış talimatı |
    | Sıcaklık | Temperature | Yanıtın rastgelelik düzeyi (0 = en tutarlı) |
    | Az atışlı öğrenme | Few-shot learning | İstemde birkaç örnek vererek görevi öğretme |
    | Düşünce zinciri | Chain-of-thought | Modelin adım adım akıl yürütmesi |
    | Halüsinasyon | Hallucination | Gerçek dışı ama ikna edici çıktı |
    | RAG | Retrieval-Augmented Generation | Belgelerden bulunan bilgiyle yanıt üretme |
    | Gömme / vektör veritabanı | Embedding / vector database | Anlamsal arama altyapısı |
    | Ajan | AI agent | Araç kullanıp çok adımlı görev yürüten model |
    | Çok kipli (multimodal) | Multimodal | Metin, görsel, ses gibi farklı girdileri işleyebilen |
    | İnce ayar | Fine-tuning | Modeli belirli bir göreve göre ek eğitimle uyarlama |

## Uygulama: aynı görev, üç asistan

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva118_rag_erisim_ornegi.ipynb) Python örneğini tarayıcıda çalıştırın: [`rag_erisim_ornegi`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva118_rag_erisim_ornegi.ipynb)

:material-account-group: **Kulüpte uygula:** Bu konu [Özverili Yapay Zekâ Kulübü](https://ozverili-yapay-zeka-kulubu.github.io/) atölyesinde adım adım çalışılıyor: [Üretken yapay zekâ ile sorumlu çalışma](https://ozverili-yapay-zeka-kulubu.github.io/atolyeler/03-uretken-yapay-zeka-ile-sorumlu-calisma/)

!!! question "Görev"
    Karadeniz Ticaret'in 20 müşteri yorumunu (`ornekler/bva118/yorumlar_ornek.csv`) analiz ettirin. İstenenler: (1) yönetici özeti, (2) en sık 3 şikâyet konusu, (3) her konu için iyileştirme önerisi ve (4) **geçerli bir JSON çıktısı**.

    Üç asistanda da **aynı istemi** kullanın:

    ```text
    --8<-- "ornekler/bva118/istem.txt"
    ```

=== "ChatGPT"

    **Sohbet arayüzü** (<https://chatgpt.com>):

    1. Yeni sohbet açın. Ataç simgesiyle `yorumlar_ornek.csv` dosyasını yükleyin.
    2. İstemi yapıştırıp gönderin.
    3. Yanıttaki JSON'u kopyalayıp bir JSON doğrulayıcıda (ör. <https://jsonlint.com>) kontrol edin.
    4. Sayıları doğrulayın: "Olumlu yorum oranı" gerçekten veriyle uyuşuyor mu? (Doğru değer: puanı 4–5 olan yorumların oranı.)

    **API ile** (Python):

    ```python
    --8<-- "ornekler/bva118/api/openai_ornegi.py"
    ```

=== "Gemini"

    **Sohbet arayüzü** (<https://gemini.google.com>):

    1. Dosyayı yükleyip aynı istemi gönderin. Gemini, Google Drive ve E-Tablolar ile bütünleşik çalışabilir.
    2. Yanıtın altındaki **"yanıtı doğrula"** (Google ile kontrol et) seçeneği, iddiaları web aramasıyla karşılaştırmaya yardımcı olur.
    3. JSON çıktısını ve oranları aynı biçimde kontrol edin.

    **API ile** (Python, Google Gen AI SDK). Google AI Studio'dan alınan anahtarla ücretsiz kota içinde deneyebilirsiniz:

    ```python
    --8<-- "ornekler/bva118/api/gemini_ornegi.py"
    ```

=== "Claude"

    **Sohbet arayüzü** (<https://claude.ai>):

    1. Dosyayı yükleyip aynı istemi gönderin.
    2. Uzun belgelerle çalışırken, analiz sonucunu ayrı bir belge veya tablo olarak isteyebilirsiniz.
    3. JSON çıktısını ve oranları aynı biçimde kontrol edin.

    **API ile** (Python):

    ```python
    --8<-- "ornekler/bva118/api/claude_ornegi.py"
    ```

!!! info "Karşılaştırmayı nasıl yapmalı?"
    Bu rehberde yanıtlar **bilerek gösterilmedi**. Asistanların yanıtları model sürümüne göre değişir, aynı istemde bile her seferinde birebir aynı olmaz ve hızla eskir. Bunun yerine kendi karşılaştırmanızı aşağıdaki ölçütlerle puanlayın (her ölçüt 1–5):

    | Ölçüt | Soru |
    |---|---|
    | Doğruluk | Olumlu yorum oranı ve örnek yorum_id'ler veriyle uyuşuyor mu? |
    | Talimata uyum | 3 madde sınırına, JSON şemasına uyuldu mu? |
    | Dayanak | Veride olmayan bir şikâyet uyduruldu mu? |
    | Kullanışlılık | Öneriler uygulanabilir mi? |
    | Tutarlılık | Aynı istem ikinci kez gönderilince sonuç ne kadar değişiyor? |

    Doğru olumlu oranı, CSV'de puanı 4 veya 5 olan yorumların sayısı bölü 20'dir. Bunu Excel veya pandas ile kendiniz hesaplayıp asistanların yanıtıyla karşılaştırın.

??? info "Çalıştırılabilir örnek: RAG'in "erişim" adımı"

    Aşağıdaki betik internet ve API gerektirmez. Şirketin dört kısa politika belgesinden soruya en uygun parçaları bulur ve modele gidecek istemi oluşturur:

    ```python
    --8<-- "ornekler/bva118/rag_erisim_ornegi.py"
    ```

    **Çıktı:**

    ```text
    Soruyla en ilgili 3 parça:
      [0.28] (iade_politikasi.md) Karadeniz Ticaret'ten aldığınız ürünleri teslim tarihinden itibaren 14 gün içinde iade edebilirsiniz.
      [0.14] (kargo_ve_teslimat.md) 500 TL ve üzeri siparişlerde kargo ücretsizdir; ...
      [0.12] (iade_politikasi.md) İade kargo ücreti, ürün kusurluysa Karadeniz Ticaret tarafından karşılanır.
    ```

    !!! danger "Bu çıktıdaki hatayı yakaladınız mı?"
        Müşteri **mont** soruyor. Belgede "**Giyim** ürünlerinde bu süre 30 gündür" yazıyor, ama TF-IDF "mont"un bir giyim ürünü olduğunu bilmediği için bu cümleyi getirmedi. Model bu bağlamla yanıt verirse müşteriye **yanlış süreyi (14 gün)** söyler.

        Bu yüzden gerçek RAG sistemleri kelime benzerliği yerine **anlamsal gömmeler** kullanır, ürün-kategori bilgisini belgeye ekler ve yanıtları test sorularıyla düzenli olarak değerlendirir. RAG'de yanıtın kalitesi en fazla **erişimin kalitesi** kadar olabilir.

??? info "Neden bu üç asistan?"

    Similarweb'in üretken yapay zekâ web trafiği verilerine göre Mayıs 2026'da en çok ziyaret edilen üç sohbet asistanı **ChatGPT** (%52,7), **Gemini** (%27,3) ve **Claude**'dur (%8,9). Stack Overflow 2025 anketinde de geliştiricilerin en çok kullandığı model aileleri OpenAI GPT, Claude ve Gemini'dir. Üçünün de ücretsiz sohbet katmanı ve Python API'si bulunur.

    | | ChatGPT | Gemini | Claude |
    |---|---|---|---|
    | Geliştirici | OpenAI | Google | Anthropic |
    | Ücretsiz sohbet katmanı | Var | Var | Var |
    | Dosya ve veri analizi | Var | Var | Var |
    | Ekosistem bütünleşmesi | Özel GPT'ler, uygulama bağlayıcıları | Google Workspace (Gmail, Drive, E-Tablolar) | Projeler, bağlayıcılar (MCP) |
    | API SDK'sı (Python) | `openai` | `google-genai` | `anthropic` |

    Açık ağırlıklı modeller (Llama, Qwen, Gemma, Mistral, DeepSeek) da [Ollama](https://ollama.com) ile kendi bilgisayarınızda çalıştırılabilir. Bu seçenek veriyi kurum dışına çıkarmadığı için KVKK açısından avantajlıdır ([BVA110](bva110-dogal-dil-isleme.md)).

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Hızlı yaygınlaşma:** Stanford Yapay Zekâ Endeksi 2026'ya göre kuruluşların yapay zekâ kullanım oranı 2025'te %88'e ulaştı. Üretken yapay zekâ, kişisel bilgisayar ve internetten daha hızlı yaygınlaşarak üç yılda nüfusun yarısından fazlasına ulaştı.
    - **Akıl yürüten modeller ve ajanlar:** Yanıt vermeden önce "düşünen" modeller ve araç kullanarak çok adımlı iş yapan **ajanlar** öne çıktı. Bilgisayar kullanma ve kod düzeltme testlerinde başarı oranları bir yılda büyük sıçrama gösterdi.
    - **Pazar dinamikleri:** ChatGPT lider konumunu korusa da web trafiği payı bir yılda belirgin biçimde azaldı, Gemini ve Claude pay kazandı.
    - **Düzenleme:** AB Yapay Zekâ Yasası'nın genel amaçlı yapay zekâ modellerine ilişkin yükümlülükleri Ağustos 2025'te başladı. Yapay zekâ içeriğinin etiketlenmesi gibi şeffaflık yükümlülükleri de 2 Ağustos 2026'dan itibaren uygulanıyor. KVKK ise Kasım 2025'te **Üretken Yapay Zekâ ve Kişisel Verilerin Korunması Rehberi**'ni yayımladı.
    - **Model Context Protocol (MCP) ve araç bağlantıları:** Asistanların şirket veritabanlarına, belgelere ve uygulamalara standart bir protokolle bağlanması yaygınlaşıyor.

## Kariyer araçları

### Kopya kağıdı: güvenli ve verimli kullanım

- [ ] Kişisel veya gizli veriyi (ad, T.C. kimlik no, müşteri listesi) **halka açık asistanlara yüklemeyin**. Kurumunuzun onayladığı kurumsal sürümü veya yerel modeli kullanın.
- [ ] İstemde rol, bağlam, görev, kurallar ve çıktı biçimini belirtin.
- [ ] "Bilmiyorsan söyle" kuralını ekleyin.
- [ ] Sayıları ve kaynakları **bağımsız olarak doğrulayın**.
- [ ] Üretilen kodu çalıştırmadan önce okuyun. Test verisiyle deneyin.
- [ ] Yapay zekâ kullandığınızı gerektiğinde (akademik çalışma, müşteri iletişimi) **beyan edin**.
- [ ] Tutarlılık gerekiyorsa API'de `temperature = 0` kullanın ve istemi sürüm kontrolünde saklayın.

??? question "Mülakat soruları"

    ??? question "Bir LLM'in ürettiği analizi yöneticinize sunmadan önce ne yaparsınız?"
        Model çıktısındaki her sayıyı veriden kendim yeniden hesaplarım. Kaynakları açıp doğrularım. Kod ürettiyse kodu okuyup çalıştırırım. Sonuçta model kullanıldığını ve doğrulama adımlarını belirtirim. Model hızlandırır, sorumluluk analistte kalır.

    ??? question "RAG ile ince ayar (fine-tuning) arasında nasıl seçim yaparsınız?"
        Bilgi sık değişiyorsa ve kaynak gösterilmesi gerekiyorsa (politikalar, ürün kataloğu) RAG kullanırım. İnce ayar ise modelin **biçimini, üslubunu veya belirli bir görevi** öğrenmesi için uygundur. Yeni bilgi öğretmek için ince ayar pahalı ve güncellenmesi zordur. Çoğu kurumsal senaryoda RAG ile başlanır.

    ??? question "Halüsinasyonu azaltmak için neler yapılabilir?"
        Modeli belgelere dayandırmak (RAG), "emin değilsen bilmiyorum de" talimatı vermek, yanıtla birlikte kaynak istemek, düşük sıcaklık kullanmak, çıktıyı yapılandırılmış biçimde (JSON şeması) istemek ve otomatik test kümeleriyle değerlendirmek. Hiçbiri sıfır hata garantisi vermez; insan denetimi gerekir.

??? note "Ücretsiz eğitim ve sertifika"

    - **Google — Generative AI Learning Path** (Google Cloud Skills Boost) ve **Google AI Essentials**.
    - **DeepLearning.AI** kısa kursları (istem mühendisliği, RAG, ajanlar).
    - **Anthropic Academy** ve **OpenAI Academy** ücretsiz içerikleri.
    - **Microsoft** yapay zekâ temelleri sertifikası (AI-900 sınavı 2026'da AI-901 ile yenileniyor). Bkz. [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"Şirket İçi Soru-Cevap Asistanı":** Bu sayfadaki bilgi bankasını genişletin (10–20 belge). Anlamsal gömme modeliyle (ör. `sentence-transformers`) erişimi iyileştirin, yerel bir modelle (Ollama) yanıt üretin ve 20 test sorusuyla doğruluğu ölçün. TF-IDF ile gömme tabanlı erişimin başarısını tablo hâlinde karşılaştırın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (16)"

    **Akademik**

    - Vaswani, A. ve diğ. (2017). Attention Is All You Need. *NeurIPS 30*. <https://arxiv.org/abs/1706.03762>
    - Brown, T. B. ve diğ. (2020). Language Models are Few-Shot Learners. *NeurIPS 33*. <https://arxiv.org/abs/2005.14165>
    - Lewis, P. ve diğ. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. *NeurIPS 33*. <https://arxiv.org/abs/2005.11401>
    - Ouyang, L. ve diğ. (2022). Training language models to follow instructions with human feedback. *NeurIPS 35*. <https://arxiv.org/abs/2203.02155>
    - Wei, J. ve diğ. (2022). Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. *NeurIPS 35*. <https://arxiv.org/abs/2201.11903>
    - Ji, Z. ve diğ. (2023). Survey of Hallucination in Natural Language Generation. *ACM Computing Surveys, 55*(12). <https://doi.org/10.1145/3571730>
    - Stanford HAI (2026). *Artificial Intelligence Index Report 2026*. <https://hai.stanford.edu/ai-index>

    **Sektörel kaynaklar, düzenlemeler ve resmi dokümantasyon**

    - KVKK (2025). *Üretken Yapay Zekâ ve Kişisel Verilerin Korunması Rehberi (15 Soruda)*. <https://www.kvkk.gov.tr/Icerik/8547/uretken-yapay-zeka-ve-kisisel-verilerin-korunmasi-rehberi-15-soruda>
    - PPC Land (2026, 11 Haziran). *ChatGPT drops to 52.7% as Claude triples its AI traffic share* (Similarweb verileri). <https://ppc.land/chatgpt-drops-to-52-7-as-claude-triples-its-ai-traffic-share>
    - Stack Overflow (2025). *Developer Survey 2025 — Technology (AI models)*. <https://survey.stackoverflow.co/2025/technology/>
    - OpenAI. *Prompt engineering guide*. <https://platform.openai.com/docs/guides/prompt-engineering>
    - Google. *Prompt design strategies (Gemini API)*. <https://ai.google.dev/gemini-api/docs/prompting-strategies>
    - Anthropic. *Prompt engineering overview*. <https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview>

    **Uygulayıcı deneyimi**

    - Huyen, C. (2025). *AI Engineering: Building Applications with Foundation Models*. O'Reilly.
    - Alammar, J. ve Grootendorst, M. (2024). *Hands-On Large Language Models*. O'Reilly.
    - Raschka, S. (2024). *Build a Large Language Model (From Scratch)*. Manning.
