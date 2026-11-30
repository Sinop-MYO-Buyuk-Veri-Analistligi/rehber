---
title: BVA113 İleri Ofis Uygulamaları
description: XLOOKUP, ÇOKETOPLA, pivot tablo, koşullu biçimlendirme ve grafik; aynı çeyrek raporu Excel, Google E-Tablolar ve LibreOffice Calc ile.
---

# BVA113 · İleri Ofis Uygulamaları

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>Microsoft Excel · Google E-Tablolar · LibreOffice Calc</span></div>

- XLOOKUP, ÇOKETOPLA, pivot tablo ve grafikle hızlı raporlama.
- **Uygulama:** aynı çeyrek satış raporu Excel, Google E-Tablolar ve LibreOffice Calc'ta.
- Türkçe–İngilizce formül sözlüğü ve klavye kısayolları.

<p class="pc">Program çıktılarına katkı: PÇ3, PÇ4, PÇ5, PÇ16 · ardından PÇ1, PÇ13, PÇ14</p>
</div>

## Ders neyi öğretir?

Ofis yazılımları veri analistinin **ilk ve en sık** kullandığı araçlardır. Bir rapor Python ile hazırlansa bile çoğu zaman yöneticiye Excel dosyası, Word belgesi ya da PowerPoint sunumu olarak ulaşır. "İleri" düzey kullanım üç beceriyi kapsar:

1. **Elektronik tablo ile analiz:** Arama fonksiyonları (`XLOOKUP`), koşullu toplama (`SUMIFS`), dinamik diziler (`FILTER`, `UNIQUE`, `SORT`), pivot tablolar, koşullu biçimlendirme, veri doğrulama, grafikler ve Power Query.
2. **Profesyonel belge:** Stiller ile otomatik içindekiler, başlık numaralandırma, kaynakça, şekil-tablo yazıları, adres mektup birleştirme (*mail merge*) ve değişiklikleri izleme.
3. **Veriyle hikâye anlatan sunum:** Asıl slayt (*slide master*), az metin + tek mesaj ilkesi, grafiği Excel'e bağlı tutma.

??? info "Devamını oku"

    !!! warning "Elektronik tabloların bilinen tuzakları"
        - **Satır sınırı:** Excel'de bir sayfada en fazla 1.048.576 satır bulunabilir. Eski `.xls` biçiminde bu sınır 65.536 satırdır. 2020'de İngiltere'de binlerce COVID-19 test sonucunun kayıtlara geçmemesine, eski `.xls` biçiminin satır sınırı yol açtı (BBC, 2020).
        - **Otomatik biçim dönüştürme:** Excel bazı metinleri kendiliğinden tarihe çevirir. Genetik literatüründeki gen adı hataları bu yüzden yaygınlaştı (Ziemann ve diğ., 2016). Kodları (ürün no, il kodu) içe aktarırken sütun türünü **Metin** seçin.
        - **Elle yapılan değişiklik izlenemez:** Tekrarlanan temizlik adımlarını Power Query'ye ya da koda taşıyın ([BVA103](bva103-veri-bilimi.md)).

## Sektörde nerede kullanılır?

??? example "Sektörlerden örnekler"

    Ofis uygulamaları **her sektörde** vardır. Aradaki fark kullanım derinliğidir:

    | Sektör | Tipik ofis görevi |
    |---|---|
    | Bankacılık / finans | Bütçe modelleri, şube performans tabloları, Power Pivot ile büyük modeller |
    | Perakende / e-ticaret | Haftalık satış raporu, stok devir hızı, kampanya takibi |
    | Kamu | Resmî yazışmalar, istatistik tabloları, e-tablo tabanlı veri toplama |
    | Sağlık | Vardiya planları, hasta yoğunluğu raporları |
    | Üretim / lojistik | Üretim planı, sevkiyat takibi, kalite kontrol çizelgeleri |
    | Eğitim | Not çizelgesi, öğrenci başarı analizi, ölçme-değerlendirme raporları |

## Formül sözlüğü (Türkçe Excel ↔ İngilizce Excel)

??? abstract "Sözlüğü aç (12 terim)"

    Türkçe Excel'de fonksiyon adları da Türkçedir ve bağımsız değişken ayırıcısı genellikle noktalı virgüldür (`;`). Google E-Tablolar ve LibreOffice çoğunlukla İngilizce adları kullanır.

    | Türkçe | İngilizce | Ne yapar? |
    |---|---|---|
    | `ÇAPRAZARA` | `XLOOKUP` | Bir değeri arayıp karşılığını getirir (DÜŞEYARA'nın modern hâli) |
    | `DÜŞEYARA` | `VLOOKUP` | Klasik dikey arama |
    | `İNDİS` + `KAÇINCI` | `INDEX` + `MATCH` | Esnek ve her sürümle uyumlu arama |
    | `ÇOKETOPLA` | `SUMIFS` | Birden çok koşula göre toplam |
    | `ÇOKEĞERSAY` | `COUNTIFS` | Birden çok koşula göre sayım |
    | `ÇOKEĞERORTALAMA` | `AVERAGEIFS` | Birden çok koşula göre ortalama |
    | `FİLTRE` | `FILTER` | Koşula uyan satırları döndürür (dinamik dizi) |
    | `BENZERSİZ` | `UNIQUE` | Tekrarsız liste |
    | `SIRALA` | `SORT` | Sıralı liste |
    | `EĞERHATA` | `IFERROR` | Hata yerine başka değer gösterir |
    | `METNEÇEVİR` | `TEXT` | Sayıyı/tarihi biçimli metne çevirir |
    | `LET` / `LAMBDA` | `LET` / `LAMBDA` | Formül içinde ara değişken / kendi fonksiyonunu tanımlama |

## Uygulama: aynı rapor, üç program

!!! question "Problem"
    Yönetim, **2025'in son çeyreği için kategori × ay satış raporu** istiyor. Rapor şu öğeleri içermelidir:

    1. Her satış satırına ürün kategorisini arama fonksiyonuyla getirin (`XLOOKUP`).
    2. Kategori × ay tablosunu `SUMIFS` ile kurun. Çeyrek toplamını ve her kategorinin payını ekleyin.
    3. Tabloya renk skalası (koşullu biçimlendirme) ve sütun grafiği ekleyin.
    4. Aynı özeti **pivot tablo** ile doğrulayın.

    Hazır kitap: [`ornekler/bva113/ceyrek_satis_raporu.xlsx`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/raw/main/ornekler/bva113/ceyrek_satis_raporu.xlsx) (3.760 satış satırı). Dosya üç programda da açılır.

=== "Microsoft Excel"

    **1. Kategori sütunu** (`Satislar` sayfası, G2 hücresi, aşağı doğru kopyalayın):
    ```text
    =ÇAPRAZARA(D2;Urunler!$A:$A;Urunler!$C:$C;"Bulunamadı")      (Türkçe)
    =XLOOKUP(D2,Urunler!$A:$A,Urunler!$C:$C,"Bulunamadı")         (İngilizce)
    ```
    **2. Özet tablo** (`Rapor` sayfası, B4 hücresi):
    ```text
    =ÇOKETOPLA(Satislar!$F:$F;Satislar!$G:$G;$A4;Satislar!$C:$C;B$3)
    ```
    `$` işaretleri sayesinde formül sağa ve aşağı kopyalandığında doğru hücreleri gösterir (karma başvuru).

    **3. Biçim ve grafik:** B4:D9 aralığını seçin, *Giriş > Koşullu Biçimlendirme > Renk Ölçekleri*. Tabloyu seçin, *Ekle > Grafikler > Kümelenmiş Sütun*.

    **4. Pivot tablo:** `Satislar` tablosunu seçin, *Ekle > PivotTable*. Satırlara `kategori`, sütunlara `ay`, değerlere `tutar_tl` (Toplam) sürükleyin. Sonuç, ÇOKETOPLA tablosuyla aynı olmalıdır.

    **Bonus:** *Ekle > Tablo* (Ctrl+T) ile veriyi resmî tabloya çevirin. Formüller `=ÇOKETOPLA(Satislar[tutar_tl]; ...)` gibi okunaklı hâle gelir ve yeni veri eklendikçe kendiliğinden genişler.

=== "Google E-Tablolar"

    Dosyayı Google Drive'a yükleyip **Google E-Tablolar ile aç** seçeneğini kullanın. Formüller aynı adlarla çalışır (`XLOOKUP` ve `SUMIFS` E-Tablolar'da desteklenir; ayırıcı dil ayarına göre virgül veya noktalı virgüldür).

    E-Tablolar'a özgü güçlü bir yol, **`QUERY`** fonksiyonudur. SQL benzeri bir dille tek formülde özet çıkarır:
    ```text
    =QUERY(Satislar!A1:G3761; "select G, sum(F) where C = '2025-11' group by G order by sum(F) desc"; 1)
    ```
    Pivot tablo için: *Ekle > Pivot tablo*. Koşullu biçim için: *Biçim > Koşullu biçimlendirme > Renk ölçeği*.

    E-Tablolar'ın artısı **eş zamanlı ortak çalışma** ve sürüm geçmişidir. Bir ekip aynı raporu aynı anda düzenleyebilir.

=== "LibreOffice Calc"

    Ücretsiz ve açık kaynaklı LibreOffice Calc dosyayı doğrudan açar.

    - `XLOOKUP` desteği **LibreOffice 24.8** sürümüyle geldi. Daha eski sürümlerde aynı işi `=INDEX(Urunler.$C:$C;MATCH(D2;Urunler.$A:$A;0))` ile yapın. (Calc'ta sayfa adı ile hücre arasında nokta kullanılır; Excel biçimindeki dosyalarda ünlem işareti de kabul edilir.)
    - `SUMIFS` aynı adla çalışır.
    - Pivot tablonun adı **Veri Pilotu**'dur: *Ekle > Pivot Tablo* (eski sürümlerde *Veri > Pivot Tablo*).
    - Koşullu biçim: *Biçim > Koşullu > Renk Ölçeği*.

    Bu rehberin hazırlanması sırasında kitaptaki formüller LibreOffice ile yeniden hesaplatılıp Python sonuçlarıyla karşılaştırıldı.

**Raporun sonucu** (LibreOffice ile hesaplanıp Python ile doğrulandı):

| Kategori | 2025-10 | 2025-11 | 2025-12 | Çeyrek toplamı | Pay |
|---|---:|---:|---:|---:|---:|
| Elektronik | 534.125 | 944.486 | 865.304 | 2.343.915 | %40,0 |
| Ev & Yaşam | 253.643 | 397.452 | 369.594 | 1.020.689 | %17,4 |
| Giyim | 219.209 | 346.744 | 264.956 | 830.909 | %14,2 |
| Gıda | 129.242 | 196.217 | 149.505 | 474.964 | %8,1 |
| Kitap & Kırtasiye | 55.834 | 85.535 | 66.029 | 207.398 | %3,5 |
| Spor & Outdoor | 264.999 | 388.084 | 327.800 | 980.882 | %16,7 |
| **TOPLAM** | | | | **5.858.758** | %100 |

Kasım ayının bütün kategorilerde zirve olması, [ortak veri setindeki](../../baslarken/ortak-veri-seti.md) indirim dönemi etkisini yansıtır.

??? example "Çalışma kitabını üreten Python betiği"
    ```python
    --8<-- "ornekler/bva113/rapor_dosyasi_olustur.py"
    ```

??? info "Neden bu üç program?"

    - **Microsoft Excel:** İş dünyasında fiilî standart. Power Query, Power Pivot ve Copilot entegrasyonu ile en kapsamlı özellik setine sahip.
    - **Google E-Tablolar:** Tarayıcıda çalışır, ücretsizdir ve ortak çalışmada çok güçlüdür. Yeni kurulan şirketlerde ve eğitimde yaygındır.
    - **LibreOffice Calc:** Lisans maliyeti olmayan, açık kaynak alternatif. Bazı kamu kurumları ve maliyet hassasiyeti olan işletmeler tercih eder. ODF açık belge biçimini kullanır.

    | | Excel | Google E-Tablolar | LibreOffice Calc |
    |---|---|---|---|
    | Ücret | Lisans / abonelik | Ücretsiz (kişisel) | Ücretsiz |
    | Çalışma ortamı | Masaüstü + web | Web | Masaüstü |
    | Ortak çalışma | İyi (OneDrive/SharePoint) | Çok iyi | Sınırlı |
    | Otomasyon | VBA, Office Scripts, Python in Excel | Apps Script | Basic, Python makroları |
    | Yapay zekâ | Copilot, `=COPILOT()` | Gemini | Eklentilerle |

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Copilot ve Gemini:** Excel'de Copilot doğal dil komutlarıyla formül, pivot ve grafik öneriyor. 2025'te duyurulan `=COPILOT()` fonksiyonu yapay zekâyı doğrudan hücre formülüne taşıdı. Google E-Tablolar'da Gemini benzer işler yapıyor. Bu özellikler ücretli lisans gerektirir ve sonuçları **mutlaka kontrol edilmelidir**.
    - **Python in Excel:** Excel hücrelerinde pandas ve Matplotlib ile Python kodu çalıştırılabiliyor. Kod Microsoft bulutunda çalışır.
    - **Dinamik diziler ve LAMBDA:** `FILTER`, `UNIQUE`, `SORT`, `LET` ve `LAMBDA` ile tek hücreden tablo üreten, kendi fonksiyonunu tanımlayan modern formül yazımı yaygınlaştı.
    - **Elektronik tablodan iş zekâsına geçiş:** Tekrarlanan raporlar Power BI gibi araçlara taşınıyor ([BVA209](../3-yariyil/bva209-veri-gorsellestirme.md)). Excel ise hızlı analiz ve ara işlem aracı olarak kalıyor.

## Kariyer araçları

### Kopya kağıdı: klavye kısayolları (Excel, Windows)

| Kısayol | İşlev |
|---|---|
| ++ctrl+t++ | Aralığı tabloya çevir |
| ++ctrl+shift+l++ | Filtreyi aç/kapat |
| ++ctrl+arrow-down++ | Verinin son satırına git |
| ++ctrl+shift+arrow-down++ | Son satıra kadar seç |
| ++f4++ | Formülde `$` başvuru türünü değiştir |
| ++alt+equal++ | Otomatik toplam |
| ++ctrl+semicolon++ | Bugünün tarihini yaz |
| ++alt+n+v++ | Pivot tablo ekle (sırayla basılır) |

??? question "Mülakat soruları"

    ??? question "DÜŞEYARA (VLOOKUP) yerine neden ÇAPRAZARA (XLOOKUP) ya da İNDİS+KAÇINCI tercih edilir?"
        DÜŞEYARA yalnızca sağa doğru arar, sütun numarası sabit olduğu için araya sütun eklenince bozulur ve varsayılan olarak yaklaşık eşleşme yapar. ÇAPRAZARA iki yöne de arar, bulunamazsa ne döneceğini tanımlamanıza izin verir ve varsayılan olarak tam eşleşme yapar. İNDİS+KAÇINCI ise eski sürümlerle de uyumlu esnek bir alternatiftir.

    ??? question "Pivot tablo ile ÇOKETOPLA ile hazırlanmış özet tablo arasında ne zaman seçim yaparsınız?"
        Keşif ve hızlı özet için pivot tablo idealdir. Formatı sabit, başka hesaplara bağlanan ve her ay aynı yerde duran raporlarda ÇOKETOPLA daha kontrollüdür. Pivot tablo verisi değiştiğinde **Yenile** gerekir, formüller ise kendiliğinden güncellenir.

    ??? question "Bir Excel dosyasını başkasına göndermeden önce neleri kontrol edersiniz?"
        Hata değerleri (`#YOK`, `#BAŞV!`), gizli satır ve sayfalar, dış bağlantılar, kişisel veriler (KVKK), sayı biçimleri, yazdırma alanı ve dosya adındaki tarih/sürüm bilgisi. Kritik raporlarda hesapları ikinci bir yöntemle doğrularım. Bu sayfada ÇOKETOPLA tablosunu pivot tablo ile karşılaştırmak buna örnektir.

??? note "Sertifikalar"

    - **Microsoft Office Specialist (MOS): Excel Associate / Expert** — sınav merkezlerinde yapılan, işverenlerin tanıdığı sertifika.
    - **Google Workspace** eğitimleri (ücretsiz) ve Google'ın veri analitiği sertifika programındaki elektronik tablo modülleri.
    - Ayrıntılı liste: [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"Etkileşimli Satış Panosu (Excel)":** Bu sayfadaki kitabı genişletin. Dilimleyici (*slicer*) ile il ve kanal filtresi ekleyin, `FILTER` ile en çok satan 10 ürünü dinamik listeleyin ve tek sayfalık bir yönetici panosu tasarlayın. Aynı panoyu Google E-Tablolar'da yeniden kurup farkları yazın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (9)"

    **Akademik**

    - Ziemann, M., Eren, Y. ve El-Osta, A. (2016). Gene name errors are widespread in the scientific literature. *Genome Biology, 17*, 177. <https://doi.org/10.1186/s13059-016-1044-7>
    - BBC News (2020, 5 Ekim). *Covid: Test error 'should never have happened' – Hancock*. <https://www.bbc.com/news/uk-54422505>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - Microsoft. *ÇAPRAZARA (XLOOKUP) işlevi*. <https://support.microsoft.com/en-us/office/xlookup-function-b7fd680e-6d10-43e6-84f9-88eae8bf5929>
    - Microsoft. *ÇOKETOPLA (SUMIFS) işlevi*. <https://support.microsoft.com/en-us/office/sumifs-function-c9e748f5-7ea7-455d-9406-611cebce642b>
    - Microsoft. *Excel'de Python*. <https://support.microsoft.com/en-us/office/introduction-to-python-in-excel-55643c2e-ff56-4168-b1ce-9428c8308545>
    - Google. *QUERY işlevi*. <https://support.google.com/docs/answer/3093343?hl=tr>
    - The Document Foundation. *LibreOffice 24.8 Sürüm Notları*. <https://wiki.documentfoundation.org/ReleaseNotes/24.8>

    **Uygulayıcı deneyimi**

    - Alexander, M., Kusleika, D. ve Walkenbach, J. (2022). *Microsoft Excel 365 Bible*. Wiley.
    - Knaflic, C. N. (2019). *Storytelling with Data: Let's Practice!* Wiley.
