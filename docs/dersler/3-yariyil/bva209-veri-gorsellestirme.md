---
title: BVA209 Veri Görselleştirme
description: Doğru grafik seçimi, algı ilkeleri, pano tasarımı ve erişilebilirlik; aynı satış panosu Power BI, Tableau ve Python ile.
---

# BVA209 · Veri Görselleştirme

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>Power BI · Tableau · Python (Matplotlib, Plotly)</span></div>

- Doğru grafik, soruyu beş saniyede yanıtlatır.
- **Uygulama:** aynı 2025 satış panosu Power BI, Tableau ve Python ile.
- Algı ilkeleri, pano tasarımı ve erişilebilirlik.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ3, PÇ4, PÇ5, PÇ8, PÇ12, PÇ14, PÇ16</p>
</div>

## Ders neyi öğretir?

Görselleştirmenin amacı süslemek değil, **bir soruyu hızlı ve doğru yanıtlamaktır**. İyi bir grafik, okuyucunun beş saniyede ana mesajı görmesini sağlar.

??? info "Hangi soru, hangi grafik?"

    | Soru | Önerilen grafik | Kaçının |
    |---|---|---|
    | Zaman içinde nasıl değişti? | Çizgi grafik | Çok sayıda dilimli pasta |
    | Kategoriler arasında karşılaştırma | Yatay çubuk (sıralı) | 3B çubuk |
    | Bütünün parçaları | Yığılmış çubuk, ağaç haritası; en fazla 3–4 dilimli pasta | 10 dilimli pasta |
    | Dağılım | Histogram, kutu grafiği | Yalnızca ortalama gösteren çubuk |
    | İki sayısal değişken ilişkisi | Saçılım grafiği | Çift eksenli çizgi |
    | Coğrafi dağılım | Renkli harita (koroplet) ve **oran** | Ham sayıyla renklendirilmiş harita (nüfusu gösterir) |
    | Tek bir sayı ve hedef | KPI kartı, madde grafiği (bullet chart) | Hız göstergesi (gauge) |

??? info "Algı ilkeleri"

    - **Konum ve uzunluk** en doğru algılanan görsel kodlamalardır. Açı ve alan daha zor karşılaştırılır. Bu yüzden çubuk grafik çoğu zaman pastadan iyidir (Wilke, 2019).
    - **Önce bakış (pre-attentive) özellikleri:** Renk, büyüklük ve konum farkları göz tarafından anında fark edilir. Vurgulamak istediğiniz tek şeyi renklendirin, gerisini gri bırakın.
    - **Veri-mürekkep oranı:** Gereksiz çerçeve, ızgara, gölge ve 3B efektleri kaldırın.
    - **Dürüstlük:** Çubuk grafikte eksen sıfırdan başlamalıdır. Belirsizlik gösterilmelidir ([BVA119](../1-yariyil/bva119-medya-okuryazarligi.md)'daki yanıltıcı grafik örneği).

??? info "Erişilebilirlik"

    Erkeklerin yaklaşık %8'inde bir tür renk görme eksikliği bulunur. Kırmızı-yeşil karşıtlığından kaçının, renk körü dostu paletler kullanın (ör. viridis) ve bilgiyi yalnızca renkle değil, etiket ve biçimle de verin. Gökkuşağı (jet) paletinin bilimsel iletişimde yanıltıcı olduğu gösterilmiştir (Crameri, Shephard ve Heron, 2020). Web'de paylaşılan panolar için WCAG kontrast ilkelerine uyun.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Pano / rapor |
    |---|---|
    | Perakende | Günlük satış, stok ve kampanya panoları |
    | Bankacılık | Şube performansı, risk göstergeleri, düzenleyici raporlar |
    | Üretim | OEE (genel ekipman verimliliği), kalite ve fire panoları |
    | Sağlık | Yatak doluluğu, acil servis bekleme süreleri |
    | Kamu | Açık veri portalları, bütçe şeffaflığı panoları |
    | Medya | Veri gazeteciliği, etkileşimli haber grafikleri |

    Programın mezun profilinde yer alan **iş zekâsı uzmanı** ve **raporlama uzmanı** rollerinin temel işi panolardır.

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (11 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Pano | Dashboard | Birden çok göstergeyi tek ekranda toplayan arayüz |
    | Temel performans göstergesi | KPI | İşin başarısını ölçen sayı |
    | Ölçü / boyut | Measure / dimension | Toplanabilen sayı / gruplama alanı |
    | Dilimleyici / filtre | Slicer / filter | Panoyu etkileşimli süzme |
    | Detaya inme | Drill-down | Özetten ayrıntıya gitme |
    | Veri modeli / yıldız şema | Data model / star schema | Olgu ve boyut tablolarının ilişkisi |
    | DAX | Data Analysis Expressions | Power BI'ın hesaplama dili |
    | Hesaplanmış alan | Calculated field | Tableau'da formülle üretilen alan |
    | Koroplet harita | Choropleth map | Bölgeleri değere göre renklendiren harita |
    | Renk paleti (sıralı/ıraksak/nitel) | Sequential/diverging/qualitative palette | Veri türüne uygun renk dizisi |
    | Veriyle hikâye anlatımı | Data storytelling | Grafiklerle bir mesajı sırayla anlatma |

## Uygulama: aynı pano, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva209_satis_panosu.ipynb) Python örneğini tarayıcıda çalıştırın: [`satis_panosu`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva209_satis_panosu.ipynb)

!!! question "Problem"
    Karadeniz Ticaret yönetimi için **2025 satış panosu** hazırlayın:

    - **5 KPI kartı:** Ciro (indirim sonrası satış tutarı), sipariş sayısı, ortalama sepet, iade oranı, yıllık büyüme
    - **Çizgi grafik:** 2024–2025 aylık ciro
    - **Yatay çubuk:** Kategoriye göre ciro
    - **Yatay çubuk:** Ciroda ilk 8 il
    - **Filtre:** Satış kanalı (Mobil / Web / Pazaryeri)

    Üç araçta da KPI'lar aynı tanımla hesaplanmalıdır. Doğru değerler şunlardır: **Ciro 16,27 M TL · Sipariş 6.378 · Ortalama sepet 2.551 TL · İade oranı %9,9 · Yıllık büyüme %73,2**

=== "Power BI"

    **Power BI Desktop** (Windows, ücretsiz) — <https://powerbi.microsoft.com/desktop>

    1. **Veri al > Metin/CSV** ile dört dosyayı yükleyin: `siparis_kalemleri`, `siparisler`, `musteriler`, `urunler`. Power Query'de tarih sütununun türünü *Tarih* yapın.
    2. **Model görünümü**nde ilişkileri kontrol edin (çoğu otomatik kurulur): `siparis_kalemleri[siparis_id]` → `siparisler[siparis_id]` (çok-bir), `siparisler[musteri_id]` → `musteriler`, `siparis_kalemleri[urun_id]` → `urunler`. Bu yapı bir **yıldız şemadır**.
    3. Aşağıdaki **Tarih tablosunu** ve **ölçüleri** ekleyin. `Tarih[Date]` → `siparisler[siparis_tarihi]` ilişkisini kurun.

        ```dax
        --8<-- "ornekler/bva209/power_bi/olcular.dax"
        ```

    4. **Kart** görselleriyle 5 KPI'ı ekleyin. *Biçim > Ekran birimleri: Milyonlar*.
    5. **Çizgi grafik:** X ekseni `Tarih[Ay]`, Y ekseni `[Ciro]`. **Kümelenmiş çubuk:** `urunler[kategori]` ve `musteriler[sehir]` (Filtreler bölmesinde *İlk N = 8*, ölçü `[Ciro]`).
    6. **Dilimleyici:** `siparisler[kanal]`. Sayfa düzeyinde `Tarih[Yıl] = 2025` filtresi ekleyin (çizgi grafik için görsel düzeyinde kaldırın).
    7. **Yayımla** ile Power BI hizmetine gönderin. Paylaşım için iş/okul hesabı ve uygun lisans gerekir.

=== "Tableau"

    **Tableau Public** (ücretsiz; çalışmalar herkese açık yayımlanır) — <https://public.tableau.com>

    1. **Bağlan > Metin dosyası** ile `siparis_kalemleri.csv`'yi açın. Diğer üç dosyayı tuvale sürükleyip **ilişkileri** (*relationships*) kurun: `siparis_id`, `musteri_id`, `urun_id`.
    2. Aşağıdaki **hesaplanmış alanları** oluşturun:

        ```text
        --8<-- "ornekler/bva209/tableau/hesaplanmis_alanlar.txt"
        ```

    3. Her grafik için ayrı bir **çalışma sayfası** açın. Çizgi için `Siparis Tarihi`'ni (Ay, sürekli) sütunlara, `Ciro`yu satırlara koyun. Çubuklar için `Kategori` ve `Sehir`; il grafiğinde *Filtre > Üst > 8, Ciro'ya göre* uygulayın.
    4. KPI'lar için her ölçüyü ayrı bir sayfada *Metin* olarak gösterin.
    5. **Yeni Pano** açın, sayfaları yerleştirin. `Kanal` filtresini ekleyip *Uygula > Bu veri kaynağını kullanan tüm öğeler* seçeneğini işaretleyin.
    6. **Dosya > Tableau Public'e kaydet** ile yayımlayın ve bağlantıyı portfolyonuza ekleyin.

=== "Python (Matplotlib + Plotly)"

    ```python
    --8<-- "ornekler/bva209/python/satis_panosu.py"
    ```

**Python çıktısı** (statik sürüm):

![Python ile üretilen satış panosu: beş KPI kartı, aylık ciro çizgisi, kategori ve il çubukları](../../assets/gorseller/bva209_pano.png)

**Etkileşimli sürüm** (üzerine gelince değer, yakınlaştırma):

<iframe src="../../../assets/gorseller/bva209_pano.html" width="100%" height="580" style="border:1px solid #ddd; border-radius:6px" title="Plotly etkileşimli satış panosu"></iframe>

!!! info "Panonun anlattığı hikâye"
    Ciro iki yılda belirgin biçimde arttı (2025'te %73). Ancak bu büyümenin önemli bir kısmı fiyat artışından geliyor (aylık ~%2,2). Kasım zirveleri kampanya etkisini gösteriyor. Elektronik ciroyu taşıyor, ama [BVA201](bva201-uygulamali-veri-analizi.md)'de gördüğümüz gibi en düşük marjlı kategori de o. İyi bir pano, bu tür bağlantıları kuran **ikinci bir sayfaya** (marj ve iade) yönlendirmelidir.

??? tip "Kendiniz deneyin"
    1. Enflasyondan arındırılmış **reel ciro** ölçüsü ekleyin ve iki çizgiyi aynı grafikte gösterin.
    2. İl grafiğini Türkiye haritasına çevirin (Power BI *Dolgulu harita*, Tableau *Harita*, Python'da Plotly `choropleth`). Harita ham ciroyu mu, kişi başı ciroyu mu göstermeli?
    3. Panoyu renk körü simülatöründe (ör. Coblis) test edin.

??? info "Neden bu üç araç?"

    - **Power BI:** Microsoft 365 ile bütünleşik olduğu için Türkiye'de kurumsal iş zekâsının en yaygın aracı. Gartner'ın analitik ve iş zekâsı platformları değerlendirmesinde uzun süredir lider konumunda.
    - **Tableau:** Görsel keşif gücüyle bilinir. Gartner 2026 değerlendirmesinde **14. kez lider** seçildi. Tableau Public ile ücretsiz portfolyo oluşturulabilir.
    - **Python (Matplotlib, Plotly):** Raporlara gömülen grafikler, otomatik üretilen görseller ve web uygulamaları (Dash, Streamlit) için.

    Programın ders içeriğinde Power BI ve Tableau ile iş zekâsı ve görselleştirme açıkça yer alıyor.

    | | Power BI | Tableau | Python |
    |---|---|---|---|
    | Ücret | Desktop ücretsiz; paylaşım lisanslı | Public ücretsiz (herkese açık); kurumsal lisanslı | Ücretsiz, açık kaynak |
    | Hesaplama dili | DAX, Power Query (M) | Hesaplanmış alanlar, LOD ifadeleri | Python |
    | Güçlü yanı | Veri modeli, Microsoft ekosistemi | Görsel keşif, esneklik | Otomasyon, tam özelleştirme |
    | Paylaşım | Power BI hizmeti, Teams | Tableau Server/Cloud, Public | HTML, Streamlit/Dash uygulaması |

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Doğal dille pano:** Power BI'da Copilot, Tableau'da Tableau Agent (Einstein) ve Looker'da Gemini; doğal dil komutlarından görsel, ölçü ve özet üretiyor. Tanımların doğruluğu yine analist tarafından kontrol edilmeli.
    - **Microsoft Fabric ile birleşme:** Power BI, Microsoft Fabric platformunun parçası oldu. Veri mühendisliği, ambar ve görselleştirme tek çatı altında toplanıyor.
    - **Anlamsal katman:** Metrik tanımlarının bir kez yapılıp tüm panolarda aynı kullanılması (Power BI anlamsal modelleri, dbt Semantic Layer, Tableau Pulse) "aynı sayı farklı panoda farklı" sorununu azaltıyor.
    - **Kod tabanlı panolar:** Streamlit, Dash, Shiny ve Evidence gibi araçlarla panolar kodla, sürüm kontrolünde tutuluyor.

## Kariyer araçları

### Kopya kağıdı: pano tasarım kontrol listesi

- [ ] Panonun **tek bir amacı** ve hedef kitlesi var mı?
- [ ] En önemli KPI sol üstte mi? (Göz Z/F şeklinde tarar.)
- [ ] Her grafiğin başlığı bir **mesaj** mı? ("Aylık ciro" yerine "Kasım kampanyası ciroyu iki katına çıkardı")
- [ ] Çubuk grafiklerde eksen sıfırdan başlıyor mu?
- [ ] Birimler (TL, %, milyon) ve tarih aralığı açık mı?
- [ ] Renkler anlamlı ve renk körü dostu mu? Vurgu rengi en fazla 1–2 öğede mi?
- [ ] Filtreler tüm görselleri doğru etkiliyor mu?
- [ ] Sayılar kaynak sistemle (ör. muhasebe) uyuşuyor mu?
- [ ] Veri en son ne zaman güncellendi? Panoda yazıyor mu?

??? question "Mülakat soruları"

    ??? question "Pasta grafik ne zaman uygundur?"
        Bütünün yalnızca 2–4 parçası varsa ve mesaj "parçalardan biri yarıdan fazla" gibi basit bir oransa uygundur. Dilim sayısı arttıkça açıları karşılaştırmak zorlaşır. Bu durumda sıralı yatay çubuk grafik daha doğru okunur.

    ??? question "DAX'ta hesaplanmış sütun ile ölçü arasındaki fark nedir?"
        Hesaplanmış sütun her satır için veri yenilendiğinde bir kez hesaplanır ve modelde yer kaplar. Ölçü ise kullanıcının filtre bağlamına göre sorgu anında hesaplanır. Toplam, oran ve KPI'lar için ölçü kullanılmalıdır.

    ??? question "Yönetici 'panoda her şey olsun' dedi. Ne yaparsınız?"
        Önce panonun hangi kararları desteklemesi gerektiğini sorarım. Ana sayfada kararla ilgili 4–6 KPI ve en fazla 3–4 grafik tutarım. Ayrıntıları detaya inme (drill-down) veya ikinci sayfalara taşırım. Kalabalık pano, hiçbir şeyi vurgulamayan panodur.

??? note "Sertifikalar"

    - **Microsoft PL-300: Power BI Data Analyst Associate** — Türkiye'de iş ilanlarında en sık aranan analist sertifikalarından biri.
    - **Tableau Certified Data Analyst** ve **Tableau Desktop Specialist**.
    - Ayrıntı: [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"İki Araçta Aynı Pano":** Bir açık veri setiyle (ör. TÜİK il bazında istatistikler) aynı panoyu Power BI ve Tableau Public'te kurun. Tableau Public bağlantısını ve Power BI ekran görüntülerini GitHub README'sine ekleyin. "Hangi araçta ne daha kolaydı?" başlıklı kısa bir değerlendirme yazın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (14)"

    **Akademik ve ders kitapları**

    - Wilke, C. O. (2019). *Fundamentals of Data Visualization*. O'Reilly. Ücretsiz: <https://clauswilke.com/dataviz/>
    - Healy, K. (2018). *Data Visualization: A Practical Introduction*. Princeton University Press. Ücretsiz: <https://socviz.co/>
    - Cairo, A. (2019). *How Charts Lie: Getting Smarter about Visual Information*. W. W. Norton.
    - Schwabish, J. (2021). *Better Data Visualizations: A Guide for Scholars, Researchers, and Wonks*. Columbia University Press.
    - Crameri, F., Shephard, G. E. ve Heron, P. J. (2020). The misuse of colour in science communication. *Nature Communications, 11*, 5444. <https://doi.org/10.1038/s41467-020-19160-7>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - Microsoft. *Power BI belgeleri*. <https://learn.microsoft.com/tr-tr/power-bi/>
    - SQLBI. *DAX Guide*. <https://dax.guide/>
    - Tableau. *Tableau Public kaynakları*. <https://public.tableau.com/app/learn/how-to-videos>
    - Tableau (2026). *2026 Gartner Magic Quadrant for Analytics and Business Intelligence Platforms*. <https://www.tableau.com/de-de/gartner-magic-quadrant>
    - Plotly. *Plotly Python belgeleri*. <https://plotly.com/python/>
    - W3C (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. <https://www.w3.org/TR/WCAG22/>

    **Uygulayıcı deneyimi**

    - Knaflic, C. N. (2019). *Storytelling with Data: Let's Practice!* Wiley.
    - Kirk, A. (2019). *Data Visualisation: A Handbook for Data Driven Design* (2. baskı). SAGE.
    - Russo, M. ve Ferrari, A. (2019). *The Definitive Guide to DAX* (2. baskı). Microsoft Press.
