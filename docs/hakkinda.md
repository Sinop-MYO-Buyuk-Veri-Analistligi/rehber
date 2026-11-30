---
title: Hakkında
description: Rehberin amacı, hazırlayan, lisanslar, kaynak gösterme, yapay zekâ desteğiyle hazırlanma süreci ve sorumluluk reddi.
---

# Hakkında

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Açık lisans</span><span>Test edilmiş kod</span><span>Kasım 2026</span></div>

- Öğrenci ve mezunların iş hayatında ihtiyaç duyacağı bilgi, belge ve uygulamalar tek yerde, açık lisansla.
- Hazırlayan: **Öğr. Gör. Veysel ÇİÇEK** · Özverili Yapay Zekâ Kulübü.
- Metinler CC BY 4.0, kodlar MIT lisanslı; rehber dersin resmî izlencesinin yerine geçmez.
</div>

## Amaç

Bu rehber, Büyük Veri Analistliği ön lisans programı öğrencilerinin ve mezunlarının iş hayatında ihtiyaç duyacağı bilgi, belge ve uygulamaları **tek bir yerde, düzenli ve açık lisanslı** olarak sunmak için hazırlanmıştır. İçerik, Sinop Üniversitesi Meslek Yüksekokulu Büyük Veri Analistliği programının dersleri ve program öğrenme çıktıları esas alınarak düzenlenmiştir.

## Hazırlayan

**Öğr. Gör. Veysel ÇİÇEK** · Özverili Yapay Zekâ Kulübü

## Nasıl hazırlandı?

- **Ders kapsamı:** Programın Öğrenci Bilgi Paketi'ndeki ders listesi, AKTS değerleri, program çıktıları ve ders–program çıktısı matrisi temel alındı.
- **Araç seçimi:** Her derste sektörde en yaygın üç araç, bağımsız anket ve pazar verilerine göre seçildi ([Araç Seçimi ve Gerekçeler](kaynaklar/platform-secimi.md)).
- **Kod ve veri:** Örneklerin çoğu, bu rehber için üretilen sentetik [Karadeniz Ticaret](baslarken/ortak-veri-seti.md) verisini kullanır. Kodlar otomatik test betiğiyle çalıştırılarak doğrulanmıştır. Lisans, ücretli hesap veya grafik arayüz gerektirdiği için çalıştırılamayan örnekler ilgili sayfada açıkça belirtilmiştir.
- **Kaynaklar:** 2016–2026 döneminin akademik yayınları, resmî belgeler, sektör raporları ve uygulayıcı deneyimleri kullanıldı ([Kaynakça](kaynaklar/kaynakca.md)).
- **Yapay zekâ desteği:** Rehberin taslak metinleri, kod örnekleri ve testleri bir yapay zekâ asistanı (Anthropic'in Claude modeli) yardımıyla hazırlandı. Olgular güncel kaynaklarla kontrol edildi ve kodlar çalıştırılarak doğrulandı. Yine de hata olabilir. Fark ettiğiniz hataları bildirmeniz rehberin gelişmesine katkı sağlar.

## Lisans

| İçerik | Lisans | Ne anlama gelir? |
|---|---|---|
| Metinler, görseller ve sözlükler | **CC BY 4.0** | Kaynak göstererek kopyalayabilir, uyarlayabilir ve ticari amaçla da kullanabilirsiniz. |
| Kod örnekleri ve betikler | **MIT** | Kodu kendi projelerinizde serbestçe kullanabilirsiniz. Lisans metnini korumanız yeterlidir. |
| Sentetik veri seti | **CC BY 4.0** | Gerçek kişi veya şirketlere ait değildir. Eğitim ve portfolyo amacıyla serbestçe kullanılabilir. |

Lisans metinleri: [LICENSE](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/LICENSE) (MIT) ve [LICENSE-ICERIK.md](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/LICENSE-ICERIK.md) (CC BY 4.0).

Rehber, telif hakkıyla korunan kitap, makale veya ders notlarının kopyalarını **içermez**. Bu eserlere yalnızca bağlantı verilir ve kaynak gösterilir.

## Kaynak gösterme

Rehberi bir çalışmada kullanırsanız şu biçimde kaynak gösterebilirsiniz:

> Çiçek, V. (2026). *Büyük Veri Analistliği Rehberi* [Çevrim içi rehber]. Özverili Yapay Zekâ Kulübü. CC BY 4.0. https://sinop-myo-buyuk-veri-analistligi.github.io/rehber/

Depodaki `CITATION.cff` dosyası sayesinde GitHub'daki **"Cite this repository"** düğmesiyle APA ve BibTeX biçimleri de alınabilir.

## Sorumluluk reddi

- Rehber, derslerin resmî izlencesinin ve öğretim elemanının yönlendirmesinin **yerine geçmez**.
- Mevzuat (KVKK, AB Yapay Zekâ Yasası, işletmede mesleki eğitim) ile ilgili sayfalar bilgilendirme amaçlıdır, **hukuki danışmanlık değildir**.
- Yazılım, sertifika, ücret ve pazar payı bilgileri **Kasım 2026** itibarıyla günceldir ve zamanla değişebilir.
- Adı geçen ürün ve markalar sahiplerine aittir. Rehberin hiçbir üreticiyle ticari ilişkisi yoktur.

## Katkı

??? info "Katkı adımları"

    Hata bildirmek, güncelleme önermek veya yeni bir örnek eklemek için deponun **Issues** ve **Pull Request** bölümlerini kullanabilirsiniz. Katkı yaparken:

    1. Kod örneklerini depo kökünden çalıştırılabilir yazın ve `python scripts/ornekleri_test_et.py` ile test edin.
    2. Kaynakları 2016–2026 döneminden seçin ve sayfanın **Kaynaklar** bölümüne ekleyin.
    3. Sözlük veya kaynak eklediyseniz `python scripts/sozluk_uret.py` ve `python scripts/kaynakca_uret.py` komutlarını çalıştırın.
    4. Siteyi yerelde `mkdocs serve` ile önizleyin.
