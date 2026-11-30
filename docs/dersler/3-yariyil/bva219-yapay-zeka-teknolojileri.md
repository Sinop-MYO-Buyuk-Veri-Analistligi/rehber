---
title: BVA219 Yapay Zekâ Teknolojileri
description: Yapay zekâ teknolojileri haritası (görü, ses, dil, öneri, ajanlar, uç YZ), YZ projelerinin yaşam döngüsü; aynı belge okuma (OCR) görevi Tesseract, EasyOCR ve Google Cloud Vision ile.
---

# BVA219 · Yapay Zekâ Teknolojileri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>Tesseract OCR · EasyOCR · Google Cloud Vision</span></div>

- Görü, ses, dil, öneri ve ajanlar: hangi teknoloji hangi işi çözer?
- **Uygulama:** faturadan bilgi çıkarma Tesseract, EasyOCR ve Google Cloud Vision ile.
- Hazır hizmet mi, açık kaynak mı? Bir YZ projesinin yaşam döngüsü.

</div>

## Ders neyi öğretir?

**Yapay zekâ** (YZ), normalde insan zekâsı gerektiren görevleri (algılama, dil, karar verme) yerine getiren sistemlerin genel adıdır. Makine öğrenmesi ve derin öğrenme, bugünkü YZ uygulamalarının çoğunun arkasındaki yöntemlerdir.

??? info "Yapay zekâ teknolojileri haritası"

    | Alan | Ne yapar? | Örnek teknolojiler / araçlar | Sektör örneği |
    |---|---|---|---|
    | **Bilgisayarlı görü** | Görüntü ve videoyu anlar | OCR, nesne tespiti (YOLO), görüntü sınıflandırma | Fatura okuma, kalite kontrol, plaka tanıma |
    | **Konuşma teknolojileri** | Sesi metne, metni sese çevirir | Whisper, bulut konuşma hizmetleri | Çağrı merkezi analizi, altyazı |
    | **Doğal dil işleme** | Metni anlar ve üretir | Transformer, LLM ([BVA110](../2-yariyil/bva110-dogal-dil-isleme.md), [BVA118](../2-yariyil/bva118-uretken-yapay-zekalar.md)) | Şikâyet sınıflandırma, özetleme |
    | **Öneri sistemleri** | Kişiye uygun ürün/içerik önerir | İşbirlikçi filtreleme, gömmeler | E-ticaret, dijital yayın |
    | **Tahmin ve karar** | Gelecek değerleri ve riskleri tahmin eder | Gradyan artırma, zaman serisi ([BVA108](../2-yariyil/bva108-ileri-veri-analitigi.md)) | Talep tahmini, kredi skoru |
    | **YZ ajanları** | Araç kullanıp çok adımlı görev yürütür | LLM + araç çağırma, MCP | Rapor hazırlama, müşteri talebi işleme |
    | **Uç (edge) YZ** | Modeli cihaz üzerinde çalıştırır | LiteRT, ONNX Runtime, küçük modeller | Akıllı kamera, telefon uygulamaları |
    | **Robotik süreç otomasyonu + YZ** | Tekrarlı ofis işlerini otomatikleştirir | RPA araçları + OCR + LLM | Fatura girişi, mutabakat |

??? info "Hazır hizmet mi, açık kaynak mı, kendi modelimiz mi?"

    | Seçenek | Artı | Eksi | Ne zaman? |
    |---|---|---|---|
    | **Bulut YZ hizmeti** (API) | Hızlı başlangıç, yüksek doğruluk, bakım yok | Kullanım başına ücret, verinin dışarı çıkması (KVKK) | Prototip, değişken hacim |
    | **Açık kaynak model** (yerel) | Ücretsiz, veri kurum içinde kalır, özelleştirilebilir | Kurulum, donanım ve bakım yükü | Gizli veri, yüksek hacim |
    | **Kendi modelini eğitmek** | Göreve en uygun çözüm | Etiketli veri, uzmanlık, zaman | Rekabet avantajı sağlayan özel görev |

??? info "Bir YZ projesinin yaşam döngüsü"

    1. **İş problemi ve başarı ölçütü:** "Fatura girişini %70 otomatikleştir, hata oranı %1'in altında kalsın."
    2. **Veri:** Örnek belgeler, etiketleme, KVKK değerlendirmesi.
    3. **Model veya hizmet seçimi:** Yukarıdaki tablo.
    4. **Değerlendirme:** Doğruluk, hız, maliyet ve **hata türleri**.
    5. **İnsan döngüde (human-in-the-loop):** Düşük güvenli sonuçları insan kontrolüne gönderme.
    6. **Yayına alma ve izleme (MLOps):** Performansın zamanla düşüp düşmediğini izleme.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 8 örnek"

    | Sektör | YZ uygulaması |
    |---|---|
    | Finans ve muhasebe | Fatura, dekont ve sözleşmelerden otomatik veri çıkarma; e-Fatura mutabakatı |
    | Bankacılık | Kimlik belgesi doğrulama, dolandırıcılık tespiti, sohbet asistanları |
    | Sigorta | Hasar fotoğraflarından ön değerlendirme |
    | Perakende | Raf görüntüsü analizi, kişiselleştirilmiş öneriler |
    | Üretim | Görsel kalite kontrol, kestirimci bakım |
    | Kamu | Belge sayısallaştırma, başvuru sınıflandırma |
    | Sağlık | Tıbbi görüntü analizi, klinik not özetleme |
    | Tarım ve balıkçılık | Uydu ve drone görüntüsüyle ürün takibi, av kayıtlarının sayısallaştırılması |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Optik karakter tanıma | Optical Character Recognition (OCR) | Görüntüdeki metni okunabilir metne çevirme |
    | Belge zekâsı | Document AI / intelligent document processing | Belgeden alan ve tablo çıkarma |
    | Nesne tespiti | Object detection | Görüntüdeki nesneleri kutu içine alma |
    | Güven puanı | Confidence score | Modelin tahmininden ne kadar emin olduğu |
    | İnsan döngüde | Human-in-the-loop | Belirsiz sonuçların insanca kontrolü |
    | Çıkarım | Inference | Eğitilmiş modelle tahmin yapma |
    | Gecikme | Latency | Bir tahminin süresi |
    | Uç yapay zekâ | Edge AI | Modelin cihazda çalışması |
    | MLOps | MLOps | Modelin yayına alınması, izlenmesi ve güncellenmesi |
    | Model kayması | Model drift | Verinin değişmesiyle performansın düşmesi |
    | Ajan | Agent | Hedefe ulaşmak için araç kullanan YZ sistemi |
    | Sorumlu yapay zekâ | Responsible AI | Adil, şeffaf, güvenli ve hesap verebilir YZ |

## Uygulama: aynı görev, üç OCR teknolojisi

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva219_tesseract_fatura_oku.ipynb) Python örneğini tarayıcıda çalıştırın: [`tesseract_fatura_oku`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva219_tesseract_fatura_oku.ipynb)

!!! question "Problem"
    Muhasebe ekibi her ay yüzlerce taranmış faturayı elle sisteme giriyor. Bir pilot için şu görev tanımlandı: **Taranmış bir faturadan fatura numarası, tarih, müşteri kodu ve genel toplamı otomatik çıkarın.** Hiçbir alan bulunamazsa belgeyi insan kontrolüne gönderin.

    Örnek belge sentetiktir ve `ornekler/bva219/fatura_gorseli_uret.py` ile üretilir. Taranmış etkisi vermek için hafif döndürme ve bulanıklık eklendi:

    ![Sentetik örnek fatura görseli](../../assets/gorseller/bva219_fatura.png){ width="560" }

=== "Tesseract (açık kaynak, klasik)"

    ```python
    --8<-- "ornekler/bva219/tesseract/fatura_oku.py"
    ```

=== "EasyOCR (açık kaynak, derin öğrenme)"

    ```python
    --8<-- "ornekler/bva219/easyocr/fatura_oku.py"
    ```

    EasyOCR her metin satırı için bir **güven puanı** döndürür. Bu puan, "insan döngüde" kuralını kurmak için kullanışlıdır: güveni 0,6'nın altındaki alanları kontrole gönderin.

=== "Google Cloud Vision (bulut hizmeti)"

    ```python
    --8<-- "ornekler/bva219/bulut/google_vision_fatura.py"
    ```

    Diğer büyük bulut sağlayıcılarının karşılığı: **Azure AI Document Intelligence** (hazır fatura modeliyle alanları doğrudan JSON olarak verir) ve **Amazon Textract** (`AnalyzeExpense` fatura/fiş analizi).

**Tesseract sonucu** (bu rehberin hazırlandığı ortamda test edildi):

```text
--- OCR çıktısı (ilk 6 satır) ---
KARADENİZ TİCARET A.Ş. (ÖRNEK)
Sinop Merkez / SİNOP - Vergi No: 0000000006      <- dikkat: son hane 0 yerine 6 okundu
SATIŞ FATURASI
Fatura No: KT2025000417

Karakter düzeyinde benzerlik: %98.6
Çıkarılan alanlar: {"fatura_no": "KT2025000417", "tarih": "14.11.2025", "musteri": "M0417", "genel_toplam_tl": "2.388,00"}
Eksik alan yok, otomatik işlenebilir.
```

!!! warning "%98,6 doğruluk yeterli mi?"
    Dört hedef alanın dördü de doğru çıkarıldı. Ancak OCR, vergi numarasının son hanesini yanlış okudu (`0` → `6`). Muhasebede tek bir rakam hatası bile ciddi sonuç doğurabilir. Bu yüzden üretim sistemlerinde OCR çıktısı **iş kurallarıyla doğrulanır**:

    - Ara toplam + KDV = genel toplam mı? (1.990,00 + 398,00 = 2.388,00 ✔)
    - Vergi numarası kontrol hanesi algoritmasından geçiyor mu?
    - Fatura numarası ERP'deki sipariş kayıtlarıyla eşleşiyor mu?

    Kuralı geçemeyen belge **insan kontrolüne** gider. Hedef, insanı tamamen çıkarmak değil, onun zamanını yalnızca şüpheli belgelere ayırmaktır.

!!! note "Diğer iki aracın test durumu"
    EasyOCR ilk çalıştırmada model indirdiği, Google Cloud Vision ise bulut hesabı gerektirdiği için bu ortamda çalıştırılamadı. Kodlar resmî belgelerdeki kullanıma göre yazıldı ve söz dizimleri denetlendi. Üç aracı kendi bilgisayarınızda aynı görsel üzerinde çalıştırıp karakter benzerliği, süre ve maliyet açısından karşılaştırmanız önerilen ödevdir.

??? info "Neden bu üç araç?"

    Bu üçlü, belge okumada sektörde kullanılan **üç temel yaklaşımı** temsil eder:

    | | Tesseract | EasyOCR | Google Cloud Vision |
    |---|---|---|---|
    | Yaklaşım | Açık kaynak, LSTM tabanlı klasik OCR motoru | Açık kaynak, derin öğrenme tabanlı algılama + tanıma | Bulut API, büyük ölçekli eğitilmiş modeller |
    | Türkçe desteği | Var (`tur` dil paketi) | Var (`tr`) | Var |
    | Maliyet | Ücretsiz | Ücretsiz | Kullanım başına ücret (aylık ücretsiz kota bulunur) |
    | Veri gizliliği | Veri kurum içinde kalır | Veri kurum içinde kalır | Veri buluta gider (KVKK değerlendirmesi gerekir) |
    | Güçlü olduğu durum | Temiz, düz taranmış belgeler | Fotoğraf, eğik ve karmaşık sahneler | Karışık düzenler, el yazısı, yüksek hacim |

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Görsel dil modelleri belgeleri "anlıyor":** Yeni nesil çok kipli modeller faturayı OCR + kural yazmadan doğrudan JSON'a çevirebiliyor. Ancak maliyet, tutarlılık ve halüsinasyon riski nedeniyle doğrulama kuralları hâlâ gerekli.
    - **YZ ajanları:** Belgeyi okuyup ERP'ye işleyen, eksik bilgiyi e-postayla soran ve sonucu raporlayan çok adımlı ajanlar pilot aşamadan üretime geçiyor. Stanford Yapay Zekâ Endeksi 2026, ajanların bilgisayar kullanma görevlerindeki başarısının bir yılda büyük sıçrama yaptığını raporluyor.
    - **Kurumsal benimseme:** Aynı rapora göre kuruluşların yapay zekâ kullanım oranı 2025'te %88'e ulaştı. Ancak benimseme oranı ile ölçülebilir değer üretme arasında hâlâ fark var.
    - **Düzenleme ve strateji:** AB Yapay Zekâ Yasası yüksek riskli sistemler için yükümlülükler getiriyor; bu yükümlülüklerin bir kısmının başlangıcı 2026'daki düzenlemeyle 2027–2028'e ertelendi. Türkiye'de **Ulusal Yapay Zekâ Stratejisi (2021–2025)** ve onu güncelleyen **2024–2025 Eylem Planı** yapay zekâ yetkinliklerinin geliştirilmesini hedefliyor. Ayrıntı: [Yapay Zekâ Etiği ve AB YZ Yasası](../../hukuk-ve-etik/yapay-zeka-yasasi-ve-etik.md).
    - **Uçta YZ:** Küçük modellerin telefon, kamera ve endüstriyel cihazlarda çalışması gecikme, maliyet ve gizlilik avantajı sağlıyor.

## Kariyer araçları

### Kopya kağıdı: YZ çözümü seçerken 10 soru

1. Problemi YZ olmadan, basit kurallarla çözebilir miyim?
2. Başarı ölçütü ne? (Doğruluk mu, hız mı, maliyet mi?)
3. Hata yaparsa bedeli ne? Kim fark eder?
4. Etiketli veri var mı, ne kadar?
5. Veri kişisel mi? Yurt dışına çıkabilir mi? (KVKK)
6. Hazır bulut hizmeti yeterli mi?
7. Aylık hacim ve birim maliyet ne kadar?
8. İnsan döngüde nasıl kurgulanacak?
9. Performans nasıl izlenecek, model ne zaman güncellenecek?
10. Kararın açıklanması gerekiyor mu? (Kredi, işe alım gibi yüksek riskli alanlar)

??? question "Mülakat soruları"

    ??? question "Bir OCR sisteminin başarısını nasıl ölçersiniz?"
        Karakter hata oranı (CER) ve kelime hata oranı (WER) gibi metin ölçütlerine bakarım. Ama işin asıl ölçütü **alan düzeyinde doğruluktur**: Fatura numarası, tarih ve tutar doğru mu? Ayrıca otomatik işlenebilen belge oranını ve insan kontrolüne giden belge oranını ölçerim. Ölçümleri farklı kalitede gerçek belgelerden oluşan bir test kümesinde yaparım.

    ??? question "Bulut YZ hizmeti ile açık kaynak model arasında nasıl seçim yaparsınız?"
        Verinin hassasiyetine (KVKK, ticari sır), hacme ve maliyete, gereken doğruluğa, ekibin bakım kapasitesine ve gecikme gereksinimine bakarım. Genellikle buluttaki hazır hizmetle hızlı bir prototip yapar, hacim ve gizlilik gereksinimleri netleşince açık kaynak veya hibrit çözümü değerlendiririm.

    ??? question "'İnsan döngüde' tasarımı neden önemlidir?"
        YZ sistemleri hata yapar ve bazı hataların bedeli yüksektir. Güven puanı düşük veya iş kuralını geçemeyen sonuçları insan kontrolüne yönlendirmek hem riski düşürür hem de düzeltilen örneklerle modeli iyileştirmek için etiketli veri üretir. Yüksek riskli YZ sistemlerinde insan gözetimi AB Yapay Zekâ Yasası'nın da temel şartlarından biridir.

??? note "Ücretsiz eğitim ve sertifika"

    - **Elements of AI** (Helsinki Üniversitesi, ücretsiz; Türkçe dahil birçok dilde).
    - **Google AI Essentials**, **Microsoft Learn** yapay zekâ eğitimleri, **Hugging Face Learn**.
    - **AWS Certified AI Practitioner**, **Microsoft Azure AI Fundamentals** (AI-901). Bkz. [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"Fiş/Fatura Okuyucu":** 20 farklı fiş fotoğrafını (kişisel veri içermeyenleri) Tesseract ve EasyOCR ile okuyun. Tarih ve toplam tutarı çıkaran kurallar yazın, alan doğruluğunu ölçün ve düşük güvenli sonuçları işaretleyen basit bir Streamlit arayüzü yapın. Sonuçları "hangi koşulda hangi araç daha iyi?" başlıklı bir raporla paylaşın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (11)"

    **Akademik**

    - Russell, S. ve Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4. baskı). Pearson.
    - Baek, Y., Lee, B., Han, D., Yun, S. ve Lee, H. (2019). Character Region Awareness for Text Detection (CRAFT). *CVPR 2019*. <https://arxiv.org/abs/1904.01941>
    - Shi, B., Bai, X. ve Yao, C. (2017). An End-to-End Trainable Neural Network for Image-Based Sequence Recognition and Its Application to Scene Text Recognition (CRNN). *IEEE TPAMI, 39*(11), 2298–2304. <https://doi.org/10.1109/TPAMI.2016.2646371>
    - Stanford HAI (2026). *Artificial Intelligence Index Report 2026*. <https://hai.stanford.edu/ai-index>

    **Sektörel kaynaklar ve resmi belgeler**

    - Tesseract OCR. *Belgeler*. <https://tesseract-ocr.github.io/>
    - JaidedAI. *EasyOCR*. <https://github.com/JaidedAI/EasyOCR>
    - Google Cloud. *Cloud Vision API — Detect text in images*. <https://cloud.google.com/vision/docs/ocr>
    - Microsoft. *Azure AI Document Intelligence*. <https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/>
    - T.C. Cumhurbaşkanlığı Dijital Dönüşüm Ofisi ve Sanayi ve Teknoloji Bakanlığı (2021). *Ulusal Yapay Zekâ Stratejisi 2021–2025*. <https://cbddo.gov.tr/uyzs>

    **Uygulayıcı deneyimi**

    - Huyen, C. (2025). *AI Engineering: Building Applications with Foundation Models*. O'Reilly.
    - University of Helsinki ve MinnaLearn. *Elements of AI* (ücretsiz çevrim içi kurs). <https://www.elementsofai.com/>
