---
title: BVA119 Medya Okuryazarlığı
description: Bilgi doğrulama, yanal okuma, görsel doğrulama ve veri okuryazarlığı; aynı viral görsel Google Lens, TinEye ve InVID-WeVerify ile doğrulanıyor.
---

# BVA119 · Medya Okuryazarlığı

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>Google Lens · TinEye · InVID-WeVerify</span></div>

- Kaynağı sorgula, iddiayı ve görseli doğrula, yanıltıcı grafiği tanı.
- **Uygulama:** aynı viral görseli Google Lens, TinEye ve InVID-WeVerify ile doğrula.
- Yapay zekâ ile üretilmiş içeriğe karşı 60 saniyelik doğrulama listesi.

</div>

## Ders neyi öğretir?

Medya okuryazarlığı, medya mesajlarına **erişme, onları çözümleme, değerlendirme ve sorumlu biçimde üretme** becerisidir. UNESCO bu beceriyi "medya ve bilgi okuryazarlığı" olarak tanımlar ve dijital vatandaşlığın temeli sayar (UNESCO, 2021).

??? info "Devamını oku"

    Veri analisti için bu ders iki yönlüdür:

    - **Tüketici olarak:** Raporlarınıza aldığınız veri, haber ve istatistiğin güvenilir olup olmadığını sorgularsınız.
    - **Üretici olarak:** Ürettiğiniz grafik ve raporların yanıltıcı olmamasından sorumlusunuz (PÇ8: verinin toplanması, değerlendirilmesi ve yayılmasında etik değerler).

??? info "Yanlış bilginin türleri"

    | Tür | Tanım | Örnek |
    |---|---|---|
    | **Yanlış bilgi** (misinformation) | Yanlış ama kasıtsız paylaşılan içerik | Eski bir deprem fotoğrafını yeni sanıp paylaşmak |
    | **Dezenformasyon** (disinformation) | Kasıtlı olarak yanıltmak için üretilen içerik | Sahte kurum logosuyla hazırlanmış "resmî açıklama" |
    | **Malinformasyon** (malinformation) | Doğru ama zarar vermek için bağlamından koparılan bilgi | Kişisel verilerin ifşası |

    Bu ayrım, UNESCO'nun gazetecilik eğitimi el kitabında ayrıntılı olarak anlatılır (Ireton ve Posetti, 2018).

??? info "Yanal okuma ve SIFT yöntemi"

    Profesyonel doğrulayıcılar bir sayfayı yukarıdan aşağı okumak yerine **yeni sekmeler açarak kaynağın kendisini araştırır**. Bu yöntemin adı **yanal okumadır** (*lateral reading*). Stanford'daki araştırmalar, bu yöntemin öğrencilerin kaynak değerlendirmesini belirgin biçimde iyileştirdiğini gösterdi (Wineburg ve diğ., 2022). Pratik bir kontrol listesi **SIFT**'tir (Caulfield ve Wineburg, 2023):

    1. **S**top — Dur. Paylaşmadan önce duygusal tepkini fark et.
    2. **I**nvestigate the source — Kaynağı araştır: Kim yayımladı, uzmanlığı ne?
    3. **F**ind better coverage — Daha iyi kaynak bul: İddiayı güvenilir başka kaynaklar da doğruluyor mu?
    4. **T**race claims — İddiayı izini sürerek orijinaline götür: Fotoğrafın, alıntının, istatistiğin ilk kaynağı ne?

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Alan | Görev |
    |---|---|
    | Medya ve doğrulama kuruluşları | Viral iddiaları ve görselleri doğrulamak (teyit.org, Doğruluk Payı, Malumatfuruş, AFP Fact Check) |
    | Kurumsal iletişim / itibar yönetimi | Şirket hakkındaki sahte haberleri tespit etmek |
    | Sosyal medya analitiği | Bot hesapları ve koordineli kampanyaları ayırt etmek ([BVA205](../3-yariyil/bva205-sosyal-ag-analizi.md)) |
    | Bankacılık ve siber güvenlik | Sahte (deepfake) ses ve video ile dolandırıcılığı fark etmek |
    | Pazar araştırması | Rakip raporlarındaki istatistikleri kaynağına kadar izlemek |
    | Veri gazeteciliği | Açık veriyle haber üretmek ve grafikleri doğru sunmak |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (10 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Doğrulama | Fact-checking / verification | İddianın ya da içeriğin doğruluğunu sınama |
    | Tersine görsel arama | Reverse image search | Görselin internetteki diğer kopyalarını bulma |
    | Üst veri | Metadata (EXIF) | Fotoğrafın tarih, cihaz, konum bilgisi |
    | Yanal okuma | Lateral reading | Kaynağı başka sekmelerde araştırma |
    | Yankı odası | Echo chamber | Yalnızca benzer görüşlerin dolaştığı ortam |
    | Filtre balonu | Filter bubble | Algoritmaların kişiye göre içerik süzmesi |
    | Derin sahte | Deepfake | Yapay zekâyla üretilmiş gerçekçi sahte görüntü/ses |
    | İçerik kimlik bilgisi | Content Credentials (C2PA) | İçeriğin kaynağını ve düzenlemelerini kaydeden standart |
    | Tıklama tuzağı | Clickbait | Abartılı başlıkla tıklama toplama |
    | Kesik eksen | Truncated axis | Sıfırdan başlamayan, farkı abartan grafik ekseni |

## Uygulama: aynı görev, üç araç

!!! question "Görev 1 — Viral görsel doğrulama"
    Sosyal medyada "Dün Sinop limanında yaşanan fırtına" başlığıyla bir fotoğraf dolaşıyor. Görevin şu soruları yanıtlamak:

    - Fotoğraf ilk ne zaman ve nerede yayımlanmış?
    - Gerçekten Sinop'u mu gösteriyor?
    - Düzenlenmiş veya yapay zekâyla üretilmiş olabilir mi?

=== "Google Lens"

    1. Görseli bilgisayara kaydedin. Tarayıcıda <https://images.google.com> adresine gidin ve kamera simgesine tıklayın (mobilde Google uygulamasındaki Lens).
    2. Görseli yükleyin. **"Görsel kaynağını bul"** (*Find image source*) seçeneğine tıklayın.
    3. Sonuçları **tarihe göre** inceleyin. Aynı fotoğraf yıllar önce başka bir şehir için kullanılmış mı?
    4. Görselin bir bölümünü (tabela, plaka, bina) kırparak ayrıca aratın. Ayrıntılar konumu ele verebilir.

    **Güçlü yanı:** En büyük dizin. Nesne, mekân ve metin tanıma (OCR) yapabilir.

=== "TinEye"

    1. <https://tineye.com> adresine görseli yükleyin veya bağlantısını yapıştırın.
    2. Sonuçları **Oldest** (en eski) seçeneğiyle sıralayın. İlk sıradaki kayıt, görselin bilinen en eski yayımıdır.
    3. **Compare** düğmesiyle kopyalar arasındaki farkları (kırpma, renk, eklenmiş nesne) inceleyin.

    **Güçlü yanı:** Aynı görselin değiştirilmiş kopyalarını bulmada ve **en eski yayını** tespit etmede başarılıdır.

=== "InVID-WeVerify"

    1. Chrome veya Firefox için **InVID-WeVerify doğrulama eklentisini** kurun. Eklenti, Avrupa Birliği destekli projelerle geliştirildi ve AFP gibi kuruluşlarca kullanılıyor.
    2. **Image > Magnifier / Forensic** sekmelerinde görseli büyütün ve düzenleme izlerini (sıkıştırma farkları) inceleyin.
    3. **Metadata** sekmesiyle EXIF bilgisini (çekim tarihi, cihaz) okuyun. Sosyal medya platformları çoğu zaman bu bilgiyi siler; bilgi yoksa bu da bir ipucudur.
    4. Video için **Keyframes** ile anahtar kareleri çıkarıp her birini tersine görsel aramayla tarayın.

    **Güçlü yanı:** Gazetecilere yönelik "tek çatı altında" doğrulama aracı (görsel adli analizi, üst veri, video kareleri, çoklu arama motoru).

!!! tip "İyi uygulama: tek araca güvenmeyin"
    Üç aracın dizinleri farklıdır. Birinde sonuç çıkmazsa diğerlerini, ayrıca Bing Görsel Arama ve Yandex Görseller'i deneyin. Bulgularınızı ekran görüntüsü ve bağlantılarla kaydedin. Silinen sayfalar için **Wayback Machine** (<https://web.archive.org>) arşivine bakın.

!!! question "Görev 2 — Veri okuryazarlığı: yanıltıcı grafik"
    [BVA107](bva107-istatistik-ve-olasilik.md)'de Mobil ve Web siparişlerinin ortalama sepet tutarları arasında **istatistiksel olarak anlamlı bir fark olmadığını** gördük (p = 0,137). Aynı veriden üretilmiş iki grafiği karşılaştırın:

<div class="grid" markdown>

![Yanıltıcı grafik: y ekseni 2500'den başlıyor ve fark çok büyük görünüyor](../../assets/gorseller/bva119_yaniltici.png){ width="360" }

![Dürüst grafik: eksen sıfırdan başlıyor, güven aralıkları gösteriliyor](../../assets/gorseller/bva119_durust.png){ width="360" }

</div>

Soldaki grafikte üç hile var: **y ekseni 2.500'den başlıyor**, **belirsizlik (güven aralığı) gösterilmiyor** ve **başlık abartılı**. Sağdaki grafik aynı veriyi dürüstçe sunuyor. Grafikleri üreten kod: `ornekler/bva119/yaniltici_grafik.py`.

??? example "Grafikleri üreten Python kodu"
    ```python
    --8<-- "ornekler/bva119/yaniltici_grafik.py"
    ```

??? info "Neden bu üç araç?"

    Tersine görsel arama ve görsel doğrulama, uluslararası doğrulama ağlarının eğitimlerinde temel beceri olarak öğretilir. **Google Lens** en büyük dizine, **TinEye** en eski yayını bulma ve kopya karşılaştırma yeteneğine, **InVID-WeVerify** ise gazetecilerin günlük kullandığı adli analiz ve üst veri araçlarına sahiptir. Üçü birlikte kullanıldığında doğrulama zinciri tamamlanır.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Üretken yapay zekâ ve derin sahteler:** Gerçekçi görsel, ses ve video üretmek herkes için kolaylaştı. Gözle tespit giderek zorlaşıyor. Bu yüzden kaynağı ve bağlamı doğrulamak, görüntüdeki "kusur" aramaktan daha güvenilir bir yöntem.
    - **İçerik kimlik bilgileri (C2PA) ve filigranlar:** Adobe, Microsoft, Google, OpenAI gibi şirketlerin desteklediği **C2PA** standardı, içeriğin nasıl üretildiğini kriptografik olarak kaydediyor. Google'ın **SynthID** filigranı da yapay zekâ ile üretilmiş içeriği işaretliyor. Doğrulama: <https://contentcredentials.org/verify>
    - **Düzenleme:** AB Yapay Zekâ Yasası'nın şeffaflık yükümlülükleri **2 Ağustos 2026**'dan itibaren uygulanıyor. Yapay zekâ ile üretilen içeriklerin (derin sahteler dahil) etiketlenmesi gerekiyor. Ayrıntı: [Yapay Zekâ Etiği ve AB YZ Yasası](../../hukuk-ve-etik/yapay-zeka-yasasi-ve-etik.md).
    - **Türkiye'de hukuki çerçeve:** 2022'de yürürlüğe giren 7418 sayılı Kanun ile Türk Ceza Kanunu'na "halkı yanıltıcı bilgiyi alenen yayma" suçu (TCK 217/A) eklendi. Bu düzenleme hakkında farklı görüşler bulunuyor. Analist olarak görev, paylaşmadan önce doğrulamak ve kaynağı açıkça belirtmektir.
    - **Yapay zekâ destekli doğrulama:** Doğrulama ekipleri iddia tespiti, çeviri ve görsel eşleştirmede yapay zekâ kullanıyor. Ancak dil modelleri de hatalı bilgi üretebildiği için insan denetimi gerekiyor.

## Kariyer araçları

### Kopya kağıdı: 60 saniyelik doğrulama kontrol listesi

- [ ] Kaynak kim? Profili yeni mi, daha önce ne paylaşmış?
- [ ] İddia başka güvenilir kaynaklarda var mı?
- [ ] Görselin en eski kopyası ne zaman yayımlanmış? (TinEye: *Oldest*)
- [ ] Görseldeki tabela, hava durumu, gölgeler iddia edilen yer ve zamanla uyumlu mu?
- [ ] Grafik ekseni sıfırdan mı başlıyor? Birim, kaynak ve tarih yazıyor mu?
- [ ] Yüzde mi, sayı mı? Hangi tabana göre?
- [ ] "Ortalama" mı, "ortanca" mı kullanılmış?
- [ ] İstatistik bir örneklemden mi geliyor? Örneklem büyüklüğü ve hata payı belirtilmiş mi?
- [ ] Doğrulama platformları (teyit.org, Doğruluk Payı, Google Fact Check Explorer) bu iddiayı incelemiş mi?

??? question "Mülakat soruları"

    ??? question "Bir raporda kullanacağınız istatistiğin güvenilir olduğunu nasıl anlarsınız?"
        Birincil kaynağa (TÜİK, Eurostat, şirketin resmî raporu) kadar izini sürerim. Ölçüm yöntemini, tarihini, örneklem büyüklüğünü ve tanımları kontrol ederim. Mümkünse ikinci bir bağımsız kaynakla karşılaştırırım. Raporda kaynağı ve erişim tarihini açıkça yazarım.

    ??? question "Hazırladığınız bir grafiğin yanıltıcı olmadığından nasıl emin olursunuz?"
        Çubuk grafiklerde ekseni sıfırdan başlatırım. Belirsizliği (güven aralığı, hata payı) gösteririm. Ölçek, birim ve kaynağı yazarım. Başlıkta veriyle desteklenmeyen yorum yapmam. Grafiği konuyu bilmeyen birine gösterip ne anladığını sorarım.

??? note "Ücretsiz eğitimler"

    - **teyit.org** ve **Doğruluk Payı** eğitim içerikleri ve doğrulama yöntemleri yazıları.
    - **Google News Initiative — Doğrulama eğitimleri** (Türkçe içerikler mevcut).
    - **UNESCO — Medya ve Bilgi Okuryazarlığı** ücretsiz çevrim içi kursları.

??? note "Portfolyo projesi önerisi"

    > **"Haftanın Grafiği":** Haberlerde veya sosyal medyada karşılaştığınız yanıltıcı bir grafiği bulun. Sorunlarını listeleyin, mümkünse verisini kaynağından alın ve dürüst bir sürümünü yeniden çizin. Üç örnekten oluşan bir blog yazısı veya GitHub sayfası hazırlayın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (12)"

    **Akademik**

    - UNESCO (2021). *Media and Information Literate Citizens: Think Critically, Click Wisely!* (Medya ve bilgi okuryazarlığı müfredatı). <https://unesdoc.unesco.org/ark:/48223/pf0000377068>
    - Ireton, C. ve Posetti, J. (Ed.) (2018). *Journalism, 'Fake News' & Disinformation: Handbook for Journalism Education and Training*. UNESCO. <https://unesdoc.unesco.org/ark:/48223/pf0000265552>
    - Wineburg, S., Breakstone, J., McGrew, S., Smith, M. D. ve Ortega, T. (2022). Lateral Reading on the Open Internet: A District-Wide Field Study in High School Government Classes. *Journal of Educational Psychology, 114*(5), 893–909. <https://doi.org/10.1037/edu0000740>
    - Vuorikari, R., Kluzer, S. ve Punie, Y. (2022). *DigComp 2.2: The Digital Competence Framework for Citizens*. Avrupa Komisyonu Ortak Araştırma Merkezi. <https://doi.org/10.2760/115376>
    - Cairo, A. (2019). *How Charts Lie: Getting Smarter about Visual Information*. W. W. Norton.

    **Sektörel kaynaklar ve araç belgeleri**

    - InVID-WeVerify doğrulama eklentisi. <https://weverify.eu/verification-plugin/>
    - TinEye. *How to use TinEye*. <https://tineye.com/how>
    - Google. *Fact Check Explorer*. <https://toolbox.google.com/factcheck/explorer>
    - C2PA. *Content Credentials* doğrulama aracı. <https://contentcredentials.org/verify>
    - teyit.org. <https://teyit.org> · Doğruluk Payı. <https://www.dogrulukpayi.com>

    **Uygulayıcı deneyimi**

    - Caulfield, M. ve Wineburg, S. (2023). *Verified: How to Think Straight, Get Duped Less, and Make Better Decisions about What to Believe Online*. University of Chicago Press.
    - Silverman, C. (Ed.) (2020). *Verification Handbook for Disinformation and Media Manipulation*. European Journalism Centre. <https://datajournalism.com/read/handbook/verification-3>
