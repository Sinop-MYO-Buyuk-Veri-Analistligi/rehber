---
title: Mülakat Hazırlığı
description: Veri analisti mülakat süreci, ortak veri setinde test edilmiş SQL soruları, Excel, istatistik, Python ve makine öğrenmesi soruları, vaka soruları, STAR yöntemi ve CV kontrol listesi.
---

# Mülakat Hazırlığı

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">SQL · Excel · İstatistik · Python</span><span>Vaka soruları</span><span>STAR</span></div>

- Süreç çoğunlukla CV taraması, teknik test, teknik mülakat ve ekip görüşmesinden oluşur.
- Junior rollerde teknik test genellikle **SQL** ve **Excel** ağırlıklıdır; SQL soruları ortak veri setinde test edildi.
- Davranışsal sorulara STAR yapısıyla yanıt verin; görüşmenin sonunda siz de soru sorun.
</div>

## Süreç genellikle nasıl işler?

```mermaid
flowchart LR
    A[CV taraması] --> B[İK ön görüşmesi]
    B --> C[Teknik test<br>SQL · Excel · vaka]
    C --> D[Teknik mülakat<br>veya vaka sunumu]
    D --> E[Yönetici /<br>ekip görüşmesi]
    E --> F[Teklif]
```

Junior rollerde teknik test çoğunlukla **SQL** ve **Excel** ağırlıklıdır. Bazı şirketler evde çözülecek küçük bir vaka (*take-home assignment*) verir ve sonucu sunmanızı ister.

## CV kontrol listesi

??? tip "CV kontrol listesi (6 madde)"

    - [ ] **Tek sayfa.** En üstte ad, e-posta, telefon, şehir, LinkedIn ve GitHub bağlantısı.
    - [ ] **Kısa bir özet** (2 satır): *"Python, SQL ve Power BI ile veri temizleme, analiz ve raporlama yapan Büyük Veri Analistliği mezunu."*
    - [ ] **Projeler bölümü** deneyimden önce gelebilir. Her proje için bir satır sonuç yazın: *"Müşteri kaybı modeli: AUC 0,75; ilk 3 risk faktörü raporlandı."*
    - [ ] Becerileri ilandaki adlarla yazın: *SQL (PostgreSQL), Power BI (DAX), Python (pandas)*.
    - [ ] Fotoğraf, doğum tarihi, medeni durum gibi işle ilgisiz kişisel bilgilere gerek yoktur. Uluslararası başvurularda bunları hiç eklemeyin.
    - [ ] Dosya adı: `Ad_Soyad_Veri_Analisti_CV.pdf`.

## Teknik sorular

=== "SQL"

    Aşağıdaki soruların tamamı [ortak veri setinde](../baslarken/ortak-veri-seti.md) DuckDB ile test edilmiştir. Önce kendiniz çözmeyi deneyin.

    ??? question "S1. 2025'te en çok ciro yapan 5 şehri bulun."
        ```sql
        SELECT m.sehir, ROUND(SUM(k.satir_tutari), 0) AS ciro
        FROM siparis_kalemleri k
        JOIN siparisler s ON s.siparis_id = k.siparis_id
        JOIN musteriler m ON m.musteri_id = s.musteri_id
        WHERE s.siparis_tarihi >= DATE '2025-01-01'
          AND s.siparis_tarihi <  DATE '2026-01-01'
        GROUP BY m.sehir
        ORDER BY ciro DESC
        LIMIT 5;
        ```
        Sonuç: İstanbul 3.816.998 · Ankara 1.964.010 · İzmir 1.524.790 · Sinop 1.089.208 · Konya 744.270 (satır tutarı toplamı, iadeler dahil).

        **Mülakatçının baktığı şey:** Tarih aralığını `BETWEEN` yerine yarı açık aralıkla (`>=` ve `<`) yazmak, saat bilgisi olan sütunlarda hatayı önler.

    ??? question "S2. Hiç sipariş vermemiş kaç müşteri var?"
        ```sql
        SELECT COUNT(*) AS siparissiz_musteri
        FROM musteriler m
        LEFT JOIN siparisler s ON s.musteri_id = m.musteri_id
        WHERE s.siparis_id IS NULL;
        ```
        Sonuç: **280**. `INNER JOIN` bu müşterileri tamamen kaybeder. `LEFT JOIN` + `IS NULL` kalıbı "eşleşmeyen kayıtları bul" sorularının standart çözümüdür.

    ??? question "S3. WHERE ile HAVING farkı nedir? En az 10 sipariş veren müşteri sayısını bulun."
        `WHERE` satırları **gruplamadan önce**, `HAVING` grupları **gruplamadan sonra** filtreler.

        ```sql
        SELECT COUNT(*) AS sadik_musteri FROM (
          SELECT musteri_id
          FROM siparisler
          GROUP BY musteri_id
          HAVING COUNT(*) >= 10
        ) t;
        ```
        Sonuç: **423**.

    ??? question "S4. Her kategoride en çok satan ürünü bulun."
        Pencere fonksiyonu (*window function*) ile grup içinde sıralama:

        ```sql
        WITH urun_adet AS (
          SELECT u.kategori, u.urun_adi, SUM(k.adet) AS toplam_adet
          FROM siparis_kalemleri k
          JOIN urunler u ON u.urun_id = k.urun_id
          GROUP BY u.kategori, u.urun_adi
        ),
        sirali AS (
          SELECT *, ROW_NUMBER() OVER (PARTITION BY kategori
                                       ORDER BY toplam_adet DESC) AS sira
          FROM urun_adet
        )
        SELECT kategori, urun_adi, toplam_adet
        FROM sirali
        WHERE sira = 1
        ORDER BY toplam_adet DESC;
        ```
        Sonuç: Elektronik — Kablosuz Mouse (658), Gıda — Organik Çay 500 g (657), Giyim — Bere (625) …

        **Ek soru:** Eşitlik durumunda iki ürünü de göstermek isteseydiniz? Yanıt: `ROW_NUMBER` yerine `RANK` kullanılır.

    ??? question "S5. Aylık ciroyu ve bir önceki aya göre yüzde değişimi hesaplayın."
        ```sql
        WITH aylik AS (
          SELECT DATE_TRUNC('month', s.siparis_tarihi) AS ay,
                 SUM(k.satir_tutari) AS ciro
          FROM siparis_kalemleri k
          JOIN siparisler s ON s.siparis_id = k.siparis_id
          GROUP BY 1
        )
        SELECT ay, ROUND(ciro, 0) AS ciro,
               ROUND(100.0 * (ciro - LAG(ciro) OVER (ORDER BY ay))
                     / LAG(ciro) OVER (ORDER BY ay), 1) AS degisim_yuzde
        FROM aylik
        ORDER BY ay;
        ```
        İlk aylar: 2024-01 525.812 · 2024-02 404.220 (−23,1) · 2024-03 560.156 (+38,6). `DATE_TRUNC` DuckDB ve PostgreSQL'de çalışır. SQL Server'da `DATETRUNC` (2022+) veya `DATEFROMPARTS` kullanılır.

    ??? question "S6. Kopya kayıtları nasıl bulursunuz?"
        ```sql
        SELECT musteri_id, COUNT(*) AS adet
        FROM musteriler_ham
        GROUP BY musteri_id
        HAVING COUNT(*) > 1;
        ```
        Ardından hangi kopyanın tutulacağını (ör. en güncel kayıt) bir iş kuralına bağlayın ve `ROW_NUMBER` ile seçin. Ayrıntı: [BVA103](../dersler/1-yariyil/bva103-veri-bilimi.md).

    Daha fazla pratik için: [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md) ve [BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md) sayfalarındaki sorgular.

=== "Excel"

    ??? question "DÜŞEYARA (VLOOKUP) ile ÇAPRAZARA (XLOOKUP) farkı nedir?"
        XLOOKUP sola doğru arayabilir, sütun numarasına bağlı değildir (sütun eklenince bozulmaz), bulunamayan değer için varsayılan sonuç verebilir ve varsayılan olarak tam eşleşme yapar. Eski Excel sürümleriyle uyum gerekiyorsa INDEX + MATCH kullanılır ([BVA113](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md)).

    ??? question "Pivot tablo ile ETOPLA/SUMIFS ne zaman tercih edilir?"
        Pivot tablo hızlı keşif ve esnek özet için idealdir. SUMIFS ise sabit biçimli, formülle güncellenen raporlarda ve başka hesaplamalara bağlanacak hücrelerde tercih edilir.

=== "İstatistik"

    ??? question "p-değeri nedir? p = 0,03 ne anlama gelir?"
        Sıfır hipotezi doğru olsaydı, gözlenen kadar (veya daha) uç bir sonucu görme olasılığıdır. p = 0,03 ve α = 0,05 ise sıfır hipotezi reddedilir. Bu, etkinin **büyük veya önemli** olduğu anlamına gelmez. Etki büyüklüğüne ve güven aralığına da bakılmalıdır ([BVA107](../dersler/1-yariyil/bva107-istatistik-ve-olasilik.md)).

    ??? question "Ortalama mı ortanca mı? Maaş verisini nasıl özetlersiniz?"
        Çarpık dağılımlarda (maaş, sepet tutarı, gelir) ortalama uç değerlerden çok etkilenir. Ortanca daha temsilîdir. En iyisi ikisini birlikte raporlamak ve dağılımı bir grafikle göstermektir.

    ??? question "Korelasyon nedensellik midir?"
        Hayır. Dondurma satışları ile boğulma vakaları birlikte artar, çünkü ikisi de sıcak havadan etkilenir (karıştırıcı değişken). Nedensellik için kontrollü deney (A/B testi) veya uygun nedensel çıkarım yöntemleri gerekir.

    ??? question "Bir A/B testi nasıl kurgulanır?"
        1) Tek bir başarı ölçütü belirleyin (ör. dönüşüm oranı). 2) Örneklem büyüklüğünü önceden hesaplayın. 3) Kullanıcıları rastgele atayın. 4) Testi planlanan süre bitmeden durdurmayın. 5) Sonucu güven aralığıyla raporlayın.

=== "Python ve makine öğrenmesi"

    ??? question "pandas'ta `merge` ile `concat` farkı nedir?"
        `merge` tabloları **ortak bir anahtar** üzerinden yan yana birleştirir (SQL JOIN gibi). `concat` tabloları **alt alta veya yan yana** ekler, anahtar eşleştirmez.

    ??? question "Aşırı öğrenme (overfitting) nedir, nasıl anlaşılır?"
        Modelin eğitim verisindeki gürültüyü ezberlemesidir. Eğitim başarısı yüksek, test başarısı belirgin biçimde düşükse aşırı öğrenme vardır. Çözümler: daha basit model, düzenlileştirme, çapraz doğrulama ve daha fazla veri ([BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md)).

    ??? question "Kayıp oranı %5 olan veride %95 doğruluk iyi midir?"
        Hayır. Herkese "kayıp değil" diyen bir model de %95 doğruluk alır. Dengesiz veride **duyarlılık (recall), kesinlik (precision), F1 ve AUC** kullanılır.

    ??? question "Veri sızıntısı (data leakage) nedir?"
        Modelin, tahmin anında bilinmeyecek bir bilgiyi eğitimde görmesidir. Örneğin müşteri kaybını tahmin ederken kayıp tarihinden sonraki siparişleri özellik olarak kullanmak. Rehberdeki kayıp etiketinin ayrı bir döneme (2026'nın ilk çeyreği) göre tanımlanmasının nedeni budur ([BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md)).

## Vaka soruları

??? question "“Geçen ay satışlar %10 düştü. Nasıl incelersiniz?”"
    Yapılandırılmış bir yanıt verin:

    1. **Veriyi doğrulayın:** Ölçüm, takip kodu veya rapor hatası olabilir mi?
    2. **Mevsimselliği kontrol edin:** Geçen yılın aynı ayına göre durum nedir?
    3. **Bileşenlere ayırın:** Ciro = sipariş sayısı × ortalama sepet. Hangisi düştü?
    4. **Kırılımlara bakın:** Kanal, şehir, kategori, yeni ve eski müşteri.
    5. **Dış etkenleri düşünün:** Rakip kampanyası, fiyat değişikliği, stok sorunu, tatil günleri.
    6. **Öneri ve sonraki adım:** Hangi kırılımda düşüş yoğunsa ona yönelik bir test önerin.

??? question "“Yeni bir panoda hangi KPI'ları gösterirdiniz?”"
    Önce panoyu kimin, hangi karar için kullanacağını sorun. Yönetim için 4–6 KPI yeterlidir: ciro, sipariş sayısı, ortalama sepet, iade oranı, büyüme. Her KPI'nın tanımını panoya yazın ([BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md)).

## Davranışsal sorular ve STAR yöntemi

??? info "STAR tablosu ve sık sorulanlar"

    Davranışsal sorulara **STAR** yapısıyla yanıt verin:

    | Harf | Anlamı | Örnek |
    |---|---|---|
    | **S**ituation | Durum | "İME'de satış ekibi raporlarının her hafta elle hazırlandığını gördüm." |
    | **T**ask | Görev | "Raporu otomatikleştirmem istendi." |
    | **A**ction | Eylem | "Veriyi SQL ile çeken, Power BI'da yenilenen bir pano kurdum." |
    | **R**esult | Sonuç | "Haftalık 4 saatlik iş 10 dakikaya indi, iki hatalı formül de bulundu." |

    Sık sorulanlar: *Kendinizden bahseder misiniz? · Bir hata yaptığınız ve düzelttiğiniz bir an? · Bir ekip arkadaşınızla anlaşmazlık? · Teknik bir konuyu teknik olmayan birine nasıl anlattınız?* İngilizce örnek yanıtlar için: [YD101](../dersler/3-yariyil/yd101-yabanci-dil-1.md).

## Siz ne sormalısınız?

- Ekipte veri hangi araçlarla saklanıyor ve analiz ediliyor?
- İlk üç ayda benden beklenen başarılı sonuç nedir?
- Analizlerin sonucu karar süreçlerine nasıl giriyor?
- Ekipte öğrenme ve mentorluk nasıl destekleniyor?

## Pratik platformları

??? info "Dört platform"

    | Platform | Ne için? |
    |---|---|
    | **LeetCode** (SQL 50 çalışma planı) | SQL pratik |
    | **HackerRank** (SQL, Python) | Şirketlerin de kullandığı test ortamı |
    | **StrataScratch**, **DataLemur** | Gerçek şirket mülakatlarından derlenmiş veri soruları |
    | **Kaggle** | Veri setleri ve not defterleri ile vaka pratiği |

## Kaynaklar

??? quote "Kaynakları göster (4)"

    - Huo, K. ve Singh, N. (2021). *Ace the Data Science Interview*. Ace the Data Science Interview, Inc.
    - Huyen, C. (2021). *Introduction to Machine Learning Interviews*. Ücretsiz: <https://huyenchip.com/ml-interviews-book/>
    - Kohavi, R., Tang, D. ve Xu, Y. (2020). *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing*. Cambridge University Press.
    - Kahneman, D., Sibony, O. ve Sunstein, C. R. (2021). *Noise: A Flaw in Human Judgment*. Little, Brown Spark. (Mülakatlarda yapılandırılmış değerlendirmenin önemi üzerine.)
