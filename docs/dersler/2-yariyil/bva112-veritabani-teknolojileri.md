---
title: BVA112 Veritabanı Teknolojileri
description: İlişkisel model, normalizasyon, SQL, indeks, işlem yönetimi ve NoSQL; aynı şema ve analitik sorgu PostgreSQL, MySQL ve SQL Server'da.
---

# BVA112 · Veritabanı Teknolojileri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">2. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>PostgreSQL · MySQL / MariaDB · Microsoft SQL Server</span></div>

- Veriyi güvenli, tutarlı ve hızlı sorgulanır biçimde sakla.
- **Uygulama:** aynı şema ve analitik sorgu PostgreSQL, MySQL ve SQL Server'da.
- Normalizasyon, indeks, ACID ve NoSQL'e giriş.

<p class="pc">Program çıktılarına katkı: PÇ3, PÇ15 · ardından PÇ4, PÇ14</p>
</div>

## Ders neyi öğretir?

**Veritabanı yönetim sistemi** (VTYS), verinin çok sayıda kullanıcı tarafından aynı anda, güvenli ve tutarlı biçimde saklanmasını ve sorgulanmasını sağlar. Bir veri analistinin günlük işinin büyük kısmı **SQL** yazmaktır.

??? info "İlişkisel modelin temelleri"

    - **Tablo, satır, sütun:** Her tablo bir varlığı (müşteri, ürün, sipariş) temsil eder.
    - **Birincil anahtar** (*primary key*): Her satırı benzersiz biçimde tanımlar (`musteri_id`).
    - **Yabancı anahtar** (*foreign key*): Tablolar arası ilişkiyi kurar ve tutarlılığı korur. Var olmayan bir müşteriye sipariş yazılamaz.
    - **Normalizasyon:** Veri tekrarını ve güncelleme hatalarını önlemek için tabloları bölme ilkeleri (1NF, 2NF, 3NF). Örneğin ürün adı her sipariş satırında tekrar edilmez, `urunler` tablosunda bir kez tutulur.

??? info "SQL'in dört alt dili"

    | Alt dil | Komutlar | Ne yapar? |
    |---|---|---|
    | DDL (Veri Tanımlama) | `CREATE`, `ALTER`, `DROP` | Tablo ve yapı oluşturur |
    | DML (Veri İşleme) | `INSERT`, `UPDATE`, `DELETE` | Veriyi değiştirir |
    | DQL (Sorgulama) | `SELECT` | Veriyi okur |
    | DCL / TCL | `GRANT`, `REVOKE`, `COMMIT`, `ROLLBACK` | Yetki ve işlem yönetimi |

??? info "İşlemler (transaction) ve ACID"

    Bir bankada para transferi iki adımdır: bir hesaptan düş, diğerine ekle. İkisi birlikte ya başarılı olmalı ya da hiç olmamalıdır. **ACID** ilkeleri (atomiklik, tutarlılık, yalıtım, kalıcılık) bunu garanti eder.

??? info "NoSQL: ilişkisel olmayan veritabanları"

    | Tür | Örnek | Ne zaman? |
    |---|---|---|
    | Belge (document) | MongoDB | Esnek şemalı JSON verisi (ürün kataloğu) |
    | Anahtar-değer | Redis | Önbellek, oturum bilgisi, çok hızlı okuma |
    | Geniş sütun | Cassandra | Çok yüksek yazma hacmi (sensör, log) |
    | Graf | Neo4j | İlişki ağırlıklı veri (sosyal ağ, dolandırıcılık halkaları) |
    | Vektör | pgvector, Milvus | Anlamsal arama, RAG ([BVA118](bva118-uretken-yapay-zekalar.md)) |

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Veritabanı kullanımı | Yaygın sistemler |
    |---|---|---|
    | Bankacılık | Hesap hareketleri, müşteri kayıtları | Oracle, SQL Server, PostgreSQL |
    | E-ticaret | Sipariş, stok, sepet | PostgreSQL, MySQL, Redis |
    | Kamu | e-Devlet hizmetleri, kayıt sistemleri | Oracle, PostgreSQL, SQL Server |
    | Sağlık | Hastane bilgi sistemleri | SQL Server, Oracle, PostgreSQL |
    | Üretim | ERP sistemleri (SAP, Logo, Mikro vb.) | SQL Server, SAP HANA |
    | Web ve mobil | Kullanıcı ve içerik verisi | MySQL, PostgreSQL, MongoDB |

    Programın mezun profilindeki **veri tabanı sorumlusu** rolü doğrudan bu dersin konusudur.

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Birincil / yabancı anahtar | Primary / foreign key | Satır kimliği / tablolar arası bağ |
    | Birleştirme | Join (INNER, LEFT, RIGHT, FULL) | Tabloları ilişkiyle bağlama |
    | Gruplama | GROUP BY / HAVING | Gruplara göre özet ve grup filtresi |
    | Alt sorgu / CTE | Subquery / Common Table Expression (WITH) | Sorgu içinde sorgu |
    | Pencere fonksiyonu | Window function (OVER) | Satırları gruplamadan sıralama, kümülatif toplam |
    | İndeks | Index | Aramayı hızlandıran yapı (B-ağacı) |
    | Sorgu planı | Execution plan (EXPLAIN) | Veritabanının sorguyu nasıl çalıştıracağı |
    | İşlem | Transaction | Bir arada başarılması gereken komutlar |
    | Görünüm | View | Kaydedilmiş sorgu |
    | Saklı yordam | Stored procedure | Veritabanında saklanan program |
    | Normalizasyon | Normalization | Tekrarı azaltan tablo tasarımı |
    | ETL / ELT | Extract-Transform-Load | Veriyi çıkarma, dönüştürme, yükleme |

## Uygulama: aynı şema ve sorgu, üç veritabanı

!!! question "Problem"
    1. Ortak veri setindeki dört tablo (müşteriler, ürünler, siparişler, sipariş kalemleri) için **birincil ve yabancı anahtarlı** bir şema kurun.
    2. CSV dosyalarını veritabanına yükleyin ve gerekli indeksleri ekleyin.
    3. **2025 yılında her ilin en çok ciro getiren kategorisini** ve bu kategorinin il içindeki payını bulun. Ciroya göre ilk 5 ili listeleyin. Sorguda CTE (`WITH`), dört tablolu `JOIN` ve iki **pencere fonksiyonu** (`RANK`, `SUM OVER`) kullanın.

=== "PostgreSQL"

    ```sql
    --8<-- "ornekler/bva112/postgresql/il_kategori_analizi.sql"
    ```

=== "MySQL / MariaDB"

    ```sql
    --8<-- "ornekler/bva112/mysql/il_kategori_analizi.sql"
    ```

=== "SQL Server (T-SQL)"

    ```sql
    --8<-- "ornekler/bva112/sqlserver/il_kategori_analizi.sql"
    ```

**Sonuç** (PostgreSQL 16 ve MariaDB 10.11'de birebir aynı çıktı alındı; SQL Server sürümü aynı mantıkla yazıldı ancak bu ortamda çalıştırılamadı):

| il | kategori | ciro (TL) | il içindeki pay (%) |
|---|---|---:|---:|
| İstanbul | Elektronik | 1.434.905 | 37,6 |
| Ankara | Elektronik | 769.792 | 39,2 |
| İzmir | Elektronik | 698.874 | 45,8 |
| Sinop | Elektronik | 428.713 | 39,4 |
| Antalya | Elektronik | 370.434 | 51,2 |

Elektronik kategorisi birim fiyatı yüksek olduğu için her ilde ciroda ilk sırada. Asıl dikkat çekici bilgi **pay** sütunundadır: Antalya'da cironun yarısından fazlası tek kategoriden geliyor, yani bu ilde kategori çeşitliliği düşük.

??? info "SQL lehçeleri: aynı iş, farklı yazım"

    | İş | PostgreSQL | MySQL | SQL Server |
    |---|---|---|---|
    | İlk n satır | `LIMIT 5` | `LIMIT 5` | `SELECT TOP (5)` |
    | CSV yükleme | `\copy` / `COPY` | `LOAD DATA [LOCAL] INFILE` | `BULK INSERT` |
    | Otomatik artan sayı | `GENERATED ALWAYS AS IDENTITY` | `AUTO_INCREMENT` | `IDENTITY(1,1)` |
    | Yıl | `EXTRACT(YEAR FROM t)` | `YEAR(t)` | `YEAR(t)` |
    | Ay başı | `date_trunc('month', t)` | `DATE_FORMAT(t, '%Y-%m-01')` | `DATETRUNC(month, t)` (2022+) |
    | Metin birleştirme | `a \|\| b` | `CONCAT(a, b)` | `a + b` veya `CONCAT(a, b)` |
    | Boşsa varsayılan | `COALESCE(x, 0)` | `COALESCE` / `IFNULL` | `COALESCE` / `ISNULL` |
    | Sorgu planı | `EXPLAIN ANALYZE` | `EXPLAIN ANALYZE` (8.0.18+) | Gerçek yürütme planı (SSMS) |
    | Unicode metin | `TEXT` / `VARCHAR` (UTF-8) | `utf8mb4` karakter seti | `NVARCHAR` |

    !!! tip "Kendiniz deneyin"
        1. Sorguyu `EXPLAIN ANALYZE` ile çalıştırın. `ix_siparis_tarih` indeksini silip tekrar deneyin. Plan değişiyor mu?
        2. `RANK()` yerine `ROW_NUMBER()` ve `DENSE_RANK()` kullanın. Eşit ciroda ne fark eder?
        3. Her müşterinin **ilk siparişi ile ikinci siparişi arasındaki gün farkını** `LAG()` pencere fonksiyonuyla bulun.
        4. Bir `VIEW` oluşturup Power BI veya Excel'den bu görünüme bağlanın.

??? info "Neden bu üç veritabanı?"

    Stack Overflow 2025 anketine göre geliştiricilerin en çok kullandığı veritabanları **PostgreSQL** (%55,6), **MySQL** (%40,5), SQLite (%37,5) ve **Microsoft SQL Server**'dır (%30,1). SQLite gömülü bir dosya veritabanı olduğu için sunuculu üç sistem seçildi:

    - **PostgreSQL:** Açık kaynak, standartlara en uyumlu ve en hızlı büyüyen sistem. JSON, coğrafi veri (PostGIS) ve vektör araması (pgvector) eklentileriyle çok yönlü.
    - **MySQL / MariaDB:** Web uygulamalarının klasik veritabanı. Hosting firmalarında ve e-ticaret altyapılarında yaygın. MariaDB, MySQL'in topluluk çatalıdır ve büyük ölçüde uyumludur.
    - **SQL Server:** Kurumsal yazılımların, ERP sistemlerinin ve Microsoft ekosisteminin (Power BI, Azure) veritabanı. Türkiye'de bankacılık, sağlık ve üretim sektörlerinde çok yaygın. Ücretsiz **Express** ve **Developer** sürümleri vardır.

    Bankacılık ve kamuda yaygın olan **Oracle Database** da benzer SQL kullanır. Bu derste öğrenilen standart SQL büyük ölçüde Oracle'a da aktarılabilir.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **PostgreSQL'in yükselişi:** PostgreSQL, Stack Overflow anketlerinde son yıllarda en çok kullanılan veritabanı konumuna yerleşti. Uzantı ekosistemi (pgvector, TimescaleDB, PostGIS) onu "her işe yarayan" veritabanı yaptı.
    - **Vektör arama ve yapay zekâ:** İlişkisel veritabanları anlamsal aramayı destekliyor. Örnekler PostgreSQL'de pgvector, SQL Server 2025'te yerleşik vektör veri tipi ve MySQL'deki HeatWave vektör özellikleridir.
    - **Doğal dilden SQL'e (text-to-SQL):** Dil modelleri doğal dildeki sorulardan SQL üretebiliyor. Üretilen sorgunun doğruluğunu kontrol etmek (özellikle JOIN koşulları ve filtreler) analistin sorumluluğu olmaya devam ediyor.
    - **Sunucusuz ve yönetilen veritabanları:** Amazon Aurora, Azure SQL, Google AlloyDB ve Neon gibi hizmetler kurulum ve bakım yükünü azaltıyor.
    - **Araç değişimi:** Microsoft, Şubat 2025'te duyurduğu üzere Azure Data Studio'yu 2026 başında emekliye ayırdı. SQL Server geliştirme için VS Code **mssql** eklentisini ve SSMS'i öneriyor.

## Kariyer araçları

### Kopya kağıdı: SQL yazım sırası ve çalışma sırası

```text
YAZIM SIRASI                    ÇALIŞMA SIRASI (mantıksal)
SELECT   sütunlar               1. FROM / JOIN    (tabloları al, birleştir)
FROM     tablo                  2. WHERE          (satırları süz)
JOIN     ... ON ...             3. GROUP BY       (grupla)
WHERE    satır koşulu           4. HAVING         (grupları süz)
GROUP BY sütunlar               5. SELECT         (sütunları hesapla, pencere fonksiyonları)
HAVING   grup koşulu            6. ORDER BY       (sırala)
ORDER BY sıralama               7. LIMIT / TOP    (kes)
LIMIT    n
```

Bu sıra, "neden `WHERE` içinde `SELECT`'te verdiğim takma adı kullanamıyorum?" sorusunun yanıtıdır.

??? question "Mülakat soruları"

    ??? question "WHERE ile HAVING arasındaki fark nedir?"
        `WHERE` gruplamadan önce tek tek satırları süzer. `HAVING` ise `GROUP BY` sonrası oluşan grupları süzer. Örneğin "toplam cirosu 1 milyon TL'yi aşan iller" için `HAVING SUM(ciro) > 1000000` kullanılır.

    ??? question "LEFT JOIN sonrası satır sayısı neden arttı?"
        Sağdaki tabloda bir anahtarın birden fazla eşleşmesi varsa, soldaki satır her eşleşme için tekrarlanır (bire-çok ilişki). Toplam alırken bu durum değerleri şişirebilir. Önce sağ tabloyu gruplayıp sonra birleştirmek bu sorunu çözer.

    ??? question "İndeks her zaman iyi midir?"
        Hayır. İndeks okumayı hızlandırır ama her `INSERT/UPDATE` işleminde güncellenmesi gerektiği için yazmayı yavaşlatır ve disk kaplar. Seçiciliği düşük sütunlarda (ör. cinsiyet) faydası azdır. İndeksin işe yarayıp yaramadığına sorgu planına bakarak karar veririm.

    ??? question "Pencere fonksiyonu ile GROUP BY arasındaki fark nedir?"
        `GROUP BY` satırları birleştirip her grup için tek satır döndürür. Pencere fonksiyonu (`OVER`) ise satır sayısını korur ve her satırın yanına grup bilgisini ekler. "Her satışın, ilin toplam satışı içindeki payı" sorusu pencere fonksiyonuyla tek sorguda yanıtlanır.

??? note "Pratik ve sertifika"

    - **SQLBolt**, **SQLZoo**, **HackerRank SQL** ve **LeetCode Database** problemleri (ücretsiz).
    - **Microsoft Learn** — SQL Server ve Azure SQL eğitimleri; **DP-900** Azure Data Fundamentals sertifikası.
    - **Oracle Database SQL Certified Associate**.
    - Ayrıntılı liste: [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"Karadeniz Ticaret Veri Ambarı":** Ortak veri setinden bir yıldız şema (*star schema*) tasarlayın: `olgu_satis` tablosu ve `boyut_musteri`, `boyut_urun`, `boyut_tarih` boyut tabloları. ER diyagramını çizin, SQL betiklerini yazın ve Power BI'ı bu şemaya bağlayın. Repoda şema diyagramını, betikleri ve örnek sorguları paylaşın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (13)"

    **Akademik ve ders kitapları**

    - Silberschatz, A., Korth, H. F. ve Sudarshan, S. (2019). *Database System Concepts* (7. baskı). McGraw-Hill.
    - Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.
    - Elmasri, R. ve Navathe, S. B. (2016). *Fundamentals of Database Systems* (7. baskı). Pearson.

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - PostgreSQL Global Development Group. *PostgreSQL 16 belgeleri*. <https://www.postgresql.org/docs/16/>
    - Oracle. *MySQL 8.4 Reference Manual*. <https://dev.mysql.com/doc/refman/8.4/en/>
    - Microsoft. *SQL Server teknik belgeleri*. <https://learn.microsoft.com/tr-tr/sql/sql-server/>
    - Microsoft. *BULK INSERT (Transact-SQL)*. <https://learn.microsoft.com/en-us/sql/t-sql/statements/bulk-insert-transact-sql>
    - Stack Overflow (2025). *Developer Survey 2025 — Databases*. <https://survey.stackoverflow.co/2025/technology/>
    - pgvector. <https://github.com/pgvector/pgvector>
    - Microsoft. *What's happening to Azure Data Studio?* <https://learn.microsoft.com/en-us/azure-data-studio/whats-happening-azure-data-studio>

    **Uygulayıcı deneyimi**

    - Tanimura, C. (2021). *SQL for Data Analysis*. O'Reilly.
    - Beaulieu, A. (2020). *Learning SQL* (3. baskı). O'Reilly.
    - Winand, M. *Use The Index, Luke!* (çevrim içi, sürekli güncellenir). <https://use-the-index-luke.com/>
