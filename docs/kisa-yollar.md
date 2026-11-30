---
title: Kısa Yollar
description: Her gün işe yarayan kısa yollar; sık yapılan 10 işin Python, SQL, R ve Excel karşılıkları (test edildi), klavye kısayolları, hızlı karar tabloları, Git komutları ve 24 dersin kopya kağıtları.
---

# Kısa Yollar

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">10 iş · 4 araç</span><span>Test edildi</span><span>24 kopya kağıdı</span></div>

- Sık yapılan 10 iş Python, SQL, R ve Excel'de; kodlar ortak veride çalıştırıldı, üç aracın aynı sonucu verdiği otomatik olarak doğrulandı.
- Bir sekmeyi (ör. **SQL**) seçtiğinizde sayfadaki bütün örnekler o araçla açılır.
- Ayrıca klavye kısayolları, hızlı karar tabloları, Git komutları ve her dersin kopya kağıdı.
</div>

## 1. Sık yapılan 10 iş, dört araçta

Tam kodlar: [`kisa_yollar.py`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/ornekler/kisa_yollar/kisa_yollar.py) · [`kisa_yollar.sql`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/ornekler/kisa_yollar/kisa_yollar.sql) · [`kisa_yollar.R`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/ornekler/kisa_yollar/kisa_yollar.R). Excel formülleri **Türkçe Excel** için yazılmıştır: işlev adları Türkçe, ayırıcı noktalı virgüldür. İngilizce adları parantez içinde verilmiştir.

??? example "1) Eksik değer oranı"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g1"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g1"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g1"
        ```

    === "Excel"

        `=BOŞLUKSAY(C2:C1868)/SATIRSAY(C2:C1868)` (`COUNTBLANK`, `ROWS`)

    **Sonuç:** Ham müşteri tablosunda yaş sütununun **%2,46**'sı boş (46 / 1.867 kayıt).

??? example "2) Kopya kayıt sayısı"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g2"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g2"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g2"
        ```

    === "Excel"

        `=SATIRSAY(A2:A1868)-SATIRSAY(BENZERSİZ(A2:A1868))` (`ROWS`, `UNIQUE`; Microsoft 365). Silmek için: **Veri → Yinelenenleri Kaldır**.

    **Sonuç:** **20** müşteri numarası birden fazla kez geçiyor. Hangisinin tutulacağını bir kurala bağlayın ([BVA103](dersler/1-yariyil/bva103-veri-bilimi.md)).

??? example "3) Gruplu özet (GROUP BY)"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g3"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g3"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g3"
        ```

    === "Excel"

        Sipariş sayısı: `=ÇOKEĞERSAY(D:D;"Mobil")` (`COUNTIFS`) · İade oranı: `=ÇOKEĞERORTALAMA(G:G;D:D;"Mobil")` (`AVERAGEIFS`). Hepsini birden görmek için **Pivot Tablo**.

    **Sonuç:** Mobil 5.252 sipariş (%9,8 iade) · Pazaryeri 2.791 (%10,4) · Web 3.060 (%9,7).

??? example "4) Yüzde dağılım"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g4"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g4"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g4"
        ```

    === "Excel"

        `=EĞERSAY(E:E;"Kredi Kartı")/BAĞ_DEĞ_DOLU_SAY(E2:E11104)` (`COUNTIF`, `COUNTA`) veya Pivot Tablo'da **Değerleri Farklı Göster → Genel Toplamın %'si**.

    **Sonuç:** Kredi kartı %56,5 · Banka kartı %19,5 · Kapıda ödeme %15,0 · Havale/EFT %9,0.

??? example "5) Tabloları birleştirme (LEFT JOIN)"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g5"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g5"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g5"
        ```

    === "Excel"

        `=ÇAPRAZARA(B2;musteriler!A:A;musteriler!B:B;"bulunamadı")` (`XLOOKUP`)

    **Sonuç:** 11.103 siparişin tamamına şehir eklendi, satır sayısı değişmedi. pandas'taki `validate="m:1"` ve R'deki `relationship = "many-to-one"`, müşteri tablosunda yanlışlıkla kopya kayıt varsa **hata vererek** satırların çoğalmasını önler.

??? example "6) Aylık toplam"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g6"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g6"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g6"
        ```

    === "Excel"

        Pivot Tablo'da tarih alanına sağ tıklayın → **Grupla** → **Aylar** ve **Yıllar**.

    **Sonuç:** 2024 Ocak 281, Şubat 241, Mart 318 sipariş.

??? example "7) Her grupta ilk 3"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g7"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g7"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g7"
        ```

    === "Excel"

        Pivot Tablo'da ürün alanının filtresi → **Değer Filtreleri → İlk 10** → **3** öğe.

    **Sonuç:** 6 kategori × 3 ürün = 18 satır. Eşit değerler olduğunda araçlar farklı ürünü seçebilir. SQL'de eşitleri de görmek için `ROW_NUMBER` yerine `RANK` kullanın.

??? example "8) Koşullu sütun (EĞER / CASE)"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g8"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g8"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g8"
        ```

    === "Excel"

        `=EĞER(F2>3;"Geç";"Zamanında")` (`IF`)

    **Sonuç:** 4.501 sipariş (%40,5) 3 günden uzun sürede teslim edilmiş.

??? example "9) Önceki döneme göre yüzde değişim"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g9"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g9"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g9"
        ```

    === "Excel"

        Aylık sayılar C sütunundaysa: `=C3/C2-1`, ardından hücreyi yüzde biçimine getirin.

    **Sonuç:** Şubat 2024'te sipariş sayısı bir önceki aya göre %14,2 azalmış, Mart'ta %32,0 artmış.

??? example "10) Aykırı değer (IQR kuralı)"

    === "Python (pandas)"

        ```python
        --8<-- "ornekler/kisa_yollar/kisa_yollar.py:g10"
        ```

    === "SQL"

        ```sql
        --8<-- "ornekler/kisa_yollar/kisa_yollar.sql:g10"
        ```

    === "R (dplyr)"

        ```r
        --8<-- "ornekler/kisa_yollar/kisa_yollar.R:g10"
        ```

    === "Excel"

        Sipariş tutarları B sütunundaysa: Q1 `=DÖRTTEBİRLİK.DHL(B:B;1)`, Q3 `=DÖRTTEBİRLİK.DHL(B:B;3)` (`QUARTILE.INC`). Üst sınır: Q3 + 1,5 × (Q3 − Q1). Aykırıları saymak için: `=EĞERSAY(B:B;">"&E4)`. Bu formülde E4 üst sınırın bulunduğu hücredir.

    **Sonuç:** Q1 = 600,00 TL, Q3 = 2.970,88 TL, üst sınır = 6.527,18 TL. **743 sipariş** aykırı değer. Dört araç da çeyrekleri aynı yöntemle (doğrusal ara değer) hesaplar. Excel'deki `DÖRTTEBİRLİK.HRC` (`QUARTILE.EXC`) farklı bir yöntem kullandığı için biraz farklı sonuç verir. Aykırı değer hata demek değildir: önce kaynağını inceleyin.

## 2. Klavye kısayolları

Kısayollar Windows ve Linux içindir. macOS'ta çoğunlukla ++ctrl++ yerine ++cmd++ kullanılır.

=== "Colab / Jupyter"

    | İş | Kısayol |
    |---|---|
    | Hücreyi çalıştır, sonrakine geç | ++shift+enter++ |
    | Hücreyi çalıştır, yerinde kal | ++ctrl+enter++ |
    | Çalıştır ve altına yeni hücre ekle | ++alt+enter++ |
    | Colab: alta / üste kod hücresi | ++ctrl+m++ ++b++ / ++ctrl+m++ ++a++ |
    | Colab: hücreyi sil | ++ctrl+m++ ++d++ |
    | Colab: metin hücresine / kod hücresine çevir | ++ctrl+m++ ++m++ / ++ctrl+m++ ++y++ |
    | Colab: tüm kısayolları göster | ++ctrl+m++ ++h++ |
    | Jupyter (komut kipinde, önce ++esc++): alta / üste hücre, sil | ++b++ / ++a++, ++d++ ++d++ |

=== "VS Code"

    | İş | Kısayol |
    |---|---|
    | Komut paleti (her komutu adıyla bulur) | ++ctrl+shift+p++ |
    | Dosyayı adıyla aç | ++ctrl+p++ |
    | Seçili satırları veya `# %%` hücresini çalıştır (Python) | ++shift+enter++ |
    | Satırı yorum yap / kaldır | ++ctrl+slash++ |
    | Satırı yukarı / aşağı taşı | ++alt+arrow-up++ / ++alt+arrow-down++ |
    | Satırı alta kopyala | ++shift+alt+arrow-down++ |
    | Aynı sözcüğün sonrakini de seç (çoklu imleç) | ++ctrl+d++ |
    | Tüm kısayolları gör ve ara | ++ctrl+k++ ++ctrl+s++ |

    Türkçe Q klavyede bazı simge tuşlarının yeri farklıdır. Bir kısayol çalışmazsa ++ctrl+k++ ++ctrl+s++ ile açılan listede komutun adını arayın.

=== "RStudio"

    | İş | Kısayol |
    |---|---|
    | Satırı veya seçimi çalıştır | ++ctrl+enter++ |
    | Tüm dosyayı çalıştır (source) | ++ctrl+shift+s++ |
    | Atama oku `<-` | ++alt+minus++ |
    | Boru işleci (`%>%` veya ayara göre yerleşik boru) | ++ctrl+shift+m++ |
    | Satırları yorum yap / kaldır | ++ctrl+shift+c++ |
    | R oturumunu yeniden başlat | ++ctrl+shift+f10++ |
    | Tüm kısayolları göster | ++alt+shift+k++ |

=== "Excel"

    | İş | Kısayol |
    |---|---|
    | Aralığı tabloya çevir | ++ctrl+t++ veya ++ctrl+l++ |
    | Filtreyi aç / kapat | ++ctrl+shift+l++ |
    | Verinin sonuna git / sonuna kadar seç | ++ctrl+arrow-down++ / ++ctrl+shift+arrow-down++ |
    | Formülde `$` başvuru türünü değiştir | ++f4++ |
    | Hızlı Doldurma (örnekten öğrenerek doldurur) | ++ctrl+e++ |
    | Hücreleri Biçimlendir | ++ctrl+1++ |
    | Özel Yapıştır (ör. yalnızca değerler) | ++ctrl+alt+v++ |
    | Şeritteki harf ipuçlarını göster | ++alt++ |

    Microsoft'un da belirttiği gibi kısayollar ABD klavye düzenine göredir. Türkçe klavyede `=` ve `;` gibi simgelerin yeri farklı olduğu için bunları içeren kısayollar farklı tuşlarla çalışabilir. ++ctrl+shift+l++ çalışmıyorsa bilgisayardaki başka bir programın (ör. AMD Software) aynı kısayolu kullanıp kullanmadığını kontrol edin.

## 3. Hızlı karar tabloları

??? tip "Hangi grafik?"

    | Amacınız | Kullanın | Kaçının |
    |---|---|---|
    | Kategorileri karşılaştırmak | Sıralanmış çubuk grafik | 3B çubuklar |
    | Zaman içindeki değişimi göstermek | Çizgi grafik | Çok sayıda çizgiyi tek grafikte |
    | Bir değişkenin dağılımını görmek | Histogram, kutu grafiği | Yalnızca ortalamayı göstermek |
    | İki sayısal değişkenin ilişkisini görmek | Serpme (scatter) grafik | — |
    | Parça–bütün ilişkisi (az kategori) | Yığılmış veya %100 çubuk | Çok dilimli pasta grafik |

    Ayrıntı: [BVA209 Veri Görselleştirme](dersler/3-yariyil/bva209-veri-gorsellestirme.md), [BVA119](dersler/1-yariyil/bva119-medya-okuryazarligi.md) (yanıltıcı grafikler).

??? tip "Hangi istatistiksel test?"

    | Soru | Test (varsayım sağlanmazsa) |
    |---|---|
    | İki bağımsız grubun ortalaması farklı mı? | Welch t testi (Mann-Whitney U) |
    | Üç veya daha fazla grubun ortalaması farklı mı? | Tek yönlü ANOVA (Kruskal-Wallis) |
    | Aynı kişilerde önce–sonra farkı var mı? | Eşleştirilmiş t testi (Wilcoxon işaretli sıralar) |
    | İki kategorik değişken ilişkili mi? | Ki-kare bağımsızlık testi (beklenen sıklıklar küçükse Fisher kesin testi) |
    | İki sayısal değişken birlikte değişiyor mu? | Pearson korelasyonu (Spearman) |

    p-değerinin yanında etki büyüklüğünü ve güven aralığını da raporlayın. Ayrıntı: [BVA107](dersler/1-yariyil/bva107-istatistik-ve-olasilik.md).

??? tip "Hangi başarı ölçütü?"

    | Problem | Ölçüt | Dikkat |
    |---|---|---|
    | Sınıflandırma, sınıflar dengeli | Doğruluk (accuracy) | Karışıklık matrisine de bakın |
    | Sınıflandırma, sınıflar dengesiz | Duyarlılık, kesinlik, F1, ROC AUC | Doğruluk yanıltıcıdır |
    | Sayısal tahmin | MAE, RMSE | RMSE büyük hataları daha çok cezalandırır |
    | Satış tahmini | MAPE ve basit bir kıyas modeli (naive) | Gerçek değer sıfıra yakınsa MAPE kullanılmaz |

    Ayrıntı: [BVA104](dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA108](dersler/2-yariyil/bva108-ileri-veri-analitigi.md).

??? tip "Hangi birleştirme?"

    | İstediğiniz | SQL | pandas |
    |---|---|---|
    | Yalnızca iki tabloda da olanlar | `INNER JOIN` | `how="inner"` |
    | Soldaki tablonun tamamı | `LEFT JOIN` | `how="left"` |
    | Solda olup sağda olmayanlar | `LEFT JOIN ... WHERE sag.anahtar IS NULL` | `how="left", indicator=True` ve `_merge == "left_only"` |

## 4. Git: en sık 8 komut

??? info "Komut tablosunu göster"

    | İş | Komut |
    |---|---|
    | Durumu gör | `git status` |
    | Değişiklikleri kayda hazırla ve kaydet | `git add .` ve `git commit -m "Kısa açıklama"` |
    | GitHub'a gönder / GitHub'dan al | `git push` / `git pull` |
    | Geçmişi kısa gör | `git log --oneline` |
    | Yeni dal aç ve geç | `git switch -c yeni-ozellik` |
    | Kaydedilmemiş değişikliği geri al | `git restore dosya.py` |
    | Bir depoyu indir | `git clone <adres>` |

    Ayrıntı: [Portfolyo ve GitHub](kariyer/portfolyo.md).

## 5. Zaman kazandıran 7 alışkanlık

??? tip "Yedi alışkanlığı oku"

    1. **Ham veriyi asla üzerine yazmayın.** Temizlenmiş veriyi ayrı bir dosyaya kaydedin. Hata yaptığınızda baştan başlayabilirsiniz.
    2. **Sonuçtan önce makullük kontrolü yapın:** satır sayısı birleştirmeden sonra değişti mi, toplamlar kaynakla tutuyor mu, uç değerler gerçek mi?
    3. **Üçüncü tekrarda otomatikleştirin.** Aynı işi üçüncü kez yapıyorsanız onu bir fonksiyona, Power Query adımına veya betiğe dönüştürün.
    4. **Her analizin başına üç satır yazın:** soru, veri kaynağı ve tarih.
    5. **Yapay zekâ asistanına bağlam verin:** tablo yapısını (sütun adları ve türleri), istediğiniz çıktıyı ve kısıtları yazın. Üretilen kodu önce küçük bir örnekte deneyin. Kişisel veri paylaşmayın ([BVA118](dersler/2-yariyil/bva118-uretken-yapay-zekalar.md)).
    6. **Küçük ve sık kaydedin.** Git'te anlamlı mesajlarla sık commit, geri dönüşü kolaylaştırır.
    7. **Haftada bir kısayol öğrenin.** Yukarıdaki tablolardan her hafta birini alışkanlık hâline getirin.

## 6. Her dersin kopya kağıdı

Her ders sayfasının "Kariyer araçları" bölümünde o derse özel bir kopya kağıdı bulunur:

=== "1. yarıyıl · 8 ders"

    <div class="grid cards kartlar" markdown>

    -   **[Aynı işlem üç dilde](dersler/1-yariyil/bva101-programlama-temelleri.md#kopya-kağıdı-aynı-işlem-üç-dilde)**

        BVA101 Programlama Temelleri

    -   **[Veri temizlemede 10 temel işlem](dersler/1-yariyil/bva103-veri-bilimi.md#kopya-kağıdı-veri-temizlemede-10-temel-işlem)**

        BVA103 Veri Bilimi

    -   **[Temel kavramlar ve komutlar](dersler/1-yariyil/bva105-veri-yapilari-ve-algoritmalar.md#kopya-kağıdı)**

        BVA105 Veri Yapıları ve Algoritmalar

    -   **[Hangi test?](dersler/1-yariyil/bva107-istatistik-ve-olasilik.md#kopya-kağıdı-hangi-test)**

        BVA107 İstatistik ve Olasılık

    -   **[Temel kavramlar ve komutlar](dersler/1-yariyil/bva109-matematik.md#kopya-kağıdı)**

        BVA109 Matematik

    -   **[Klavye kısayolları (Excel, Windows)](dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md#kopya-kağıdı-klavye-kısayolları-excel-windows)**

        BVA113 İleri Ofis Uygulamaları

    -   **[60 saniyelik doğrulama kontrol listesi](dersler/1-yariyil/bva119-medya-okuryazarligi.md#kopya-kağıdı-60-saniyelik-doğrulama-kontrol-listesi)**

        BVA119 Medya Okuryazarlığı

    -   **[İyi anket sorusunun 7 kuralı](dersler/1-yariyil/bva121-arastirma-yontem-ve-teknikleri.md#kopya-kağıdı-iyi-anket-sorusunun-7-kuralı)**

        BVA121 Araştırma Yöntem ve Teknikleri

    </div>

=== "2. yarıyıl · 7 ders"

    <div class="grid cards kartlar" markdown>

    -   **[Kümeleme kontrol listesi](dersler/2-yariyil/bva102-veri-madenciligi.md#kopya-kağıdı-kümeleme-kontrol-listesi)**

        BVA102 Veri Madenciliği

    -   **[scikit-learn ile bir modelin yaşam döngüsü](dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md#kopya-kağıdı-scikit-learn-ile-bir-modelin-yaşam-döngüsü)**

        BVA104 Makine Öğrenmesinin Temelleri

    -   **[PySpark ↔ SQL ↔ pandas](dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md#kopya-kağıdı-pyspark--sql--pandas)**

        BVA106 Büyük Veri Teknolojileri

    -   **[Tahmin hata ölçütleri](dersler/2-yariyil/bva108-ileri-veri-analitigi.md#kopya-kağıdı-tahmin-hata-ölçütleri)**

        BVA108 İleri Veri Analitiği

    -   **[DDİ araç kutusu](dersler/2-yariyil/bva110-dogal-dil-isleme.md#kopya-kağıdı-ddi-araç-kutusu)**

        BVA110 Doğal Dil İşleme

    -   **[SQL yazım sırası ve çalışma sırası](dersler/2-yariyil/bva112-veritabani-teknolojileri.md#kopya-kağıdı-sql-yazım-sırası-ve-çalışma-sırası)**

        BVA112 Veritabanı Teknolojileri

    -   **[Güvenli ve verimli kullanım](dersler/2-yariyil/bva118-uretken-yapay-zekalar.md#kopya-kağıdı-güvenli-ve-verimli-kullanım)**

        BVA118 Üretken Yapay Zekâlar

    </div>

=== "3. yarıyıl · 9 ders"

    <div class="grid cards kartlar" markdown>

    -   **[Analiz raporu şablonu](dersler/3-yariyil/bva201-uygulamali-veri-analizi.md#kopya-kağıdı-analiz-raporu-şablonu)**

        BVA201 Uygulamalı Veri Analizi

    -   **[Hizmet eşlemesi](dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md#kopya-kağıdı-hizmet-eşlemesi)**

        BVA203 Büyük Veri için Bulut Bilişim

    -   **[NetworkX ↔ igraph](dersler/3-yariyil/bva205-sosyal-ag-analizi.md#kopya-kağıdı-networkx--igraph)**

        BVA205 Sosyal Ağ Analizi

    -   **[Özellik fikirleri listesi (müşteri verisi)](dersler/3-yariyil/bva207-ozellik-muhendisligi.md#kopya-kağıdı-özellik-fikirleri-listesi-müşteri-verisi)**

        BVA207 Özellik Mühendisliği

    -   **[Pano tasarım kontrol listesi](dersler/3-yariyil/bva209-veri-gorsellestirme.md#kopya-kağıdı-pano-tasarım-kontrol-listesi)**

        BVA209 Veri Görselleştirme

    -   **[Aynı kavram üç çerçevede](dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md#kopya-kağıdı-aynı-kavram-üç-çerçevede)**

        BVA213 Derin Öğrenmenin Temelleri

    -   **[YZ çözümü seçerken 10 soru](dersler/3-yariyil/bva219-yapay-zeka-teknolojileri.md#kopya-kağıdı-yz-çözümü-seçerken-10-soru)**

        BVA219 Yapay Zekâ Teknolojileri

    -   **[Veri projesi başlangıç kontrol listesi](dersler/3-yariyil/bva229-proje-yonetimi-ve-uygulamalari.md#kopya-kağıdı-veri-projesi-başlangıç-kontrol-listesi)**

        BVA229 Proje Yönetimi ve Uygulamaları

    -   **[Hazır kalıplar](dersler/3-yariyil/yd101-yabanci-dil-1.md#kopya-kağıdı-hazır-kalıplar)**

        YD101 Yabancı Dil-I

    </div>

## Kaynaklar

??? quote "Kaynakları göster (8)"

    - McKinney, W. (2022). *Python for Data Analysis* (3. baskı). O'Reilly. Ücretsiz: <https://wesmckinney.com/book/>
    - Wickham, H., Çetinkaya-Rundel, M. ve Grolemund, G. (2023). *R for Data Science* (2. baskı). O'Reilly. Ücretsiz: <https://r4ds.hadley.nz/>
    - DuckDB. *Documentation* (SQL ve pencere fonksiyonları). <https://duckdb.org/docs/>
    - Microsoft. *Windows için Excel'de klavye kısayolları*. <https://support.microsoft.com/tr-tr/office/windows-için-excel-de-klavye-kısayolları-1798d9d5-842a-42b8-9c99-9b7213f0040f>
    - Microsoft. *Excel işlevleri (kategoriye göre)*. <https://support.microsoft.com/tr-TR/Excel/excel-functions-by-category>
    - Microsoft. *Visual Studio Code — Key Bindings*. <https://code.visualstudio.com/docs/getstarted/keybindings>
    - Posit. *Keyboard Shortcuts in the RStudio IDE*. <https://support.posit.co/hc/en-us/articles/200711853-Keyboard-Shortcuts-in-the-RStudio-IDE>
    - Git. *Pro Git* kitabı (çevrim içi, güncel sürüm; Türkçe çevirisi var). <https://git-scm.com/book/tr/v2>
