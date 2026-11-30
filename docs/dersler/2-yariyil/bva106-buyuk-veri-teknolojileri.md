---
title: BVA106 Büyük Veri Teknolojileri
description: Dağıtık depolama ve işleme, Hadoop, Spark, Parquet, bölümleme, akış işleme ve lakehouse; 5 milyon olay üzerinde aynı sorgu Spark, Hive ve DuckDB ile.
---

# BVA106 · Büyük Veri Teknolojileri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">2. yarıyıl · Zorunlu</span><span>5 AKTS</span><span>Apache Spark (PySpark) · Apache Hive · DuckDB</span></div>

- Veri tek bilgisayara sığmayınca dağıtık depolama ve işleme devreye girer.
- **Uygulama:** 5 milyon olay üzerinde aynı sorgu Spark, Hive ve DuckDB ile.
- Parquet, bölümleme ve hangi aracın ne zaman seçileceği.

<p class="pc">Program çıktılarına katkı: PÇ4, PÇ13 · ardından PÇ1, PÇ3, PÇ5, PÇ11, PÇ12, PÇ16</p>
</div>

## Ders neyi öğretir?

"Büyük veri" bir boyut eşiği değil, **mevcut araçlarla işlenemeyecek kadar** büyük, hızlı ya da çeşitli veridir. Yaygın tanım "V"lerle yapılır:

| V | Anlamı | Örnek |
|---|---|---|
| **Hacim** (volume) | Çok büyük miktar | Bir e-ticaret sitesinin yıllık tıklama kayıtları (milyarlarca satır) |
| **Hız** (velocity) | Sürekli ve hızlı akış | Kart işlemleri, sensör verisi |
| **Çeşitlilik** (variety) | Farklı biçimler | Tablo + JSON + metin + görüntü |
| **Doğruluk** (veracity) | Güvenilirlik sorunu | Eksik, çelişkili, gürültülü kayıtlar |
| **Değer** (value) | İşe yararlık | Veriden karar üretebilme |

??? info "Dört temel fikir"

    1. **Dağıtık depolama:** Veri parçalara bölünüp çok sayıda makineye, yedekli olarak yayılır. Örnekler HDFS ve bulut nesne depolarıdır (Amazon S3, Azure Data Lake Storage, Google Cloud Storage).
    2. **Dağıtık işleme (veriyi değil, kodu taşı):** Hesap, verinin bulunduğu makinelerde paralel yapılır. Hadoop **MapReduce** bu fikri yaygınlaştırdı. **Apache Spark** ise işlemleri bellekte yaparak çok daha hızlı ve kolay kullanılan bir motor sundu (Zaharia ve diğ., 2016).
    3. **Sütunlu dosya biçimleri ve bölümleme:** **Parquet** gibi sütunlu biçimler yalnızca gereken sütunları okur ve iyi sıkıştırılır. Veriyi `ay=2025-03/` gibi klasörlere **bölümlemek** (*partitioning*), sorgunun gereksiz dosyaları hiç okumamasını sağlar.
    4. **Toplu ve akış işleme:** Toplu işleme (*batch*) geceleri raporlar üretir. Akış işleme (*stream*) ise veriyi geldiği anda işler (Apache Kafka, Apache Flink, Spark Structured Streaming).

??? info "Veri gölü, veri ambarı ve lakehouse"

    | Mimari | Özellik | Örnek teknolojiler |
    |---|---|---|
    | **Veri ambarı** (data warehouse) | Temizlenmiş, şemalı veri; hızlı SQL raporlama | Snowflake, BigQuery, Amazon Redshift |
    | **Veri gölü** (data lake) | Her türlü ham veri, ucuz depolama, "okurken şema" | S3 + Parquet, HDFS |
    | **Lakehouse** | Gölün esnekliği + ambarın güvenilirliği (ACID işlemler, sürümleme) | Delta Lake, Apache Iceberg, Apache Hudi |

    Lakehouse yaklaşımı, iki dünyayı tek katmanda birleştirmek için önerildi (Armbrust ve diğ., 2021) ve bugün büyük veri platformlarının yaygın mimarisi hâline geldi.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Büyük veri problemi | Tipik teknoloji |
    |---|---|---|
    | Telekom | Milyarlarca arama kaydı (CDR), şebeke kalitesi | Hadoop/Hive, Spark, Kafka |
    | Bankacılık | Gerçek zamanlı dolandırıcılık tespiti | Kafka + Flink/Spark Streaming |
    | E-ticaret | Tıklama akışı analizi, öneri sistemleri | Spark, lakehouse, Kafka |
    | Enerji | Akıllı sayaç verisi | Zaman serisi veritabanları, Spark |
    | Lojistik | Araç takip (GPS) akışları | Kafka, Flink |
    | Kamu | Büyük idari kayıtların analizi | Hadoop ekosistemi, nesne depolama |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Dağıtık dosya sistemi | Distributed file system (HDFS) | Dosyaları makinelere yayan sistem |
    | Küme | Cluster | Birlikte çalışan makineler |
    | Düğüm | Node | Kümedeki tek makine |
    | Bölümleme | Partitioning | Veriyi klasörlere/parçalara ayırma |
    | Sütunlu biçim | Columnar format (Parquet, ORC) | Sütun sütun saklama |
    | Tembel değerlendirme | Lazy evaluation | İşlemlerin "eylem" gelene kadar çalışmaması (Spark) |
    | Karıştırma | Shuffle | Verinin makineler arasında yeniden dağıtılması (pahalı) |
    | Okurken şema | Schema-on-read | Şemanın sorgu anında uygulanması (Hive) |
    | Akış işleme | Stream processing | Sürekli gelen veriyi anında işleme |
    | Konu (Kafka) | Topic | Mesajların yazıldığı kanal |
    | ACID | ACID | Atomiklik, tutarlılık, yalıtım, kalıcılık |
    | NoSQL | NoSQL | İlişkisel olmayan veritabanları (belge, anahtar-değer, sütun ailesi, graf) |

## Uygulama: aynı sorgu, üç motor

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva106_pyspark_il_ozeti.ipynb) Python örneğini tarayıcıda çalıştırın: [`pyspark_il_ozeti`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva106_pyspark_il_ozeti.ipynb)

!!! question "Problem"
    2025 yılına ait **5 milyon** satırlık tıklama ve satın alma olayı (Parquet, aylara bölümlenmiş, ~66 MB) var. **Ciroya göre ilk 5 il** için görüntüleme sayısını, satın alma sayısını, ciroyu ve **dönüşüm oranını** (satın alma / görüntüleme) bulun.

    Önce veriyi üretin (yaklaşık 20 saniye):
    ```bash
    python ornekler/bva106/buyuk_veri_uret.py
    ```

=== "Apache Spark (PySpark)"

    ```python
    --8<-- "ornekler/bva106/pyspark/il_ozeti.py"
    ```

=== "Apache Hive (HiveQL)"

    ```sql
    --8<-- "ornekler/bva106/hive/il_ozeti.hql"
    ```

    Hadoop kümeniz yoksa aynı HiveQL dosyasını Spark'ın Hive uyumlu motorunda çalıştırabilirsiniz:

    ```python
    --8<-- "ornekler/bva106/hive/hql_spark_ile_calistir.py"
    ```

=== "DuckDB"

    ```sql
    --8<-- "ornekler/bva106/duckdb/il_ozeti.sql"
    ```

**Sonuç** (üç motor da aynı tabloyu üretti):

| il | görüntüleme | satın alma | ciro (TL) | dönüşüm (%) |
|---|---:|---:|---:|---:|
| İstanbul | 1.042.317 | 78.487 | 71.364.871 | 7,53 |
| Ankara | 416.564 | 31.129 | 28.388.382 | 7,47 |
| İzmir | 334.093 | 24.836 | 22.465.628 | 7,43 |
| Sinop | 249.377 | 18.953 | 17.230.935 | 7,60 |
| Antalya | 208.403 | 15.759 | 14.280.790 | 7,56 |

**Süre (2 çekirdekli bulut sanal makinesi, bu rehberin hazırlandığı ortam):** DuckDB ≈ 0,3 sn · Spark ≈ 4 sn (oturum açılışı hariç).

!!! info "DuckDB neden bu kadar hızlı, o zaman Spark neden var?"
    5 milyon satır **tek bir bilgisayarın belleğine rahatça sığar**. Bu durumda tek makinede çalışan, sütunlu ve vektörize bir motor (DuckDB) en hızlı seçenektir. Spark ise birden fazla makineyi koordine etmek için ek yük taşır. Spark'ın gücü veri **yüzlerce GB veya TB** boyutuna çıktığında, akış verisinde ve onlarca makineden oluşan kümelerde ortaya çıkar. Doğru araç verinin boyutuna göre seçilir: "büyük veri teknolojisi kullanmak" kendi başına bir hedef değildir.

??? tip "Kendiniz deneyin"
    1. `python ornekler/bva106/buyuk_veri_uret.py 20000000` ile 20 milyon satır üretin. Süreler nasıl değişiyor?
    2. Sorguya `WHERE ay = '2025-11'` ekleyin. Bölümleme sayesinde yalnızca bir klasör okunur. Spark'ta `.explain()` ile planda *PartitionFilters* satırını bulun.
    3. Aynı veriyi CSV olarak kaydedip dosya boyutunu ve sorgu süresini Parquet ile karşılaştırın.
    4. **Polars** ile deneyin: `pl.scan_parquet(...).group_by("il").agg(...).collect()`.

??? info "Neden bu üç araç?"

    - **Apache Spark:** Dağıtık veri işlemede sektör standardı. Databricks, AWS EMR, Azure Synapse/Fabric ve Google Dataproc gibi bulut platformlarının çekirdeğinde Spark vardır. Programın ders içeriğindeki büyük veri sistemleri ile doğrudan ilişkilidir.
    - **Apache Hive:** Hadoop üzerinde SQL ile sorgulamayı mümkün kılan klasik araç. Bankacılık ve telekom gibi büyük kurumlarda Hadoop ekosistemi (Cloudera) hâlâ yaygın. Ayrıca **Hive Metastore**, modern platformlarda bile tablo kataloğu olarak kullanılıyor.
    - **DuckDB:** Hızla yaygınlaşan, kurulum gerektirmeyen gömülü analitik veritabanı (Raasveldt ve Mühleisen, 2019). Dizüstü bilgisayarda yüz milyonlarca satırı sorgulayabilir. "Tek makinede büyük veri" eğiliminin öncüsüdür.

    | | Spark | Hive | DuckDB |
    |---|---|---|---|
    | Çalışma biçimi | Dağıtık küme (veya tek makine) | Hadoop kümesi | Tek süreç, gömülü |
    | Dil | Python, SQL, Scala, Java, R | HiveQL (SQL) | SQL, Python/R API |
    | Akış verisi | Var (Structured Streaming) | Yok | Yok |
    | Kurulum | Orta (Java gerekir) | Zor (Hadoop gerekir) | Çok kolay (`pip install duckdb`) |
    | En iyi olduğu boyut | 100 GB – PB | 100 GB – PB (toplu işler) | MB – yüzlerce GB |

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Açık tablo biçimleri:** Apache Iceberg ve Delta Lake, Snowflake, Databricks, AWS ve Google gibi farklı motorların aynı veriyi paylaşmasının standardı oluyor. "Motor değiştir, veri yerinde kalsın" yaklaşımı yayılıyor.
    - **Tek makinede büyük veri:** DuckDB ve Polars, birçok iş yükünü küme kurmadan dizüstü bilgisayarda çalıştırmayı mümkün kıldı. Bulut maliyetini düşürmek isteyen şirketler bu yönde ilerliyor.
    - **Hadoop'tan buluta göç:** Şirket içi Hadoop kümeleri giderek nesne depolama + Spark/lakehouse mimarisine taşınıyor ([BVA203](../3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md)).
    - **Gerçek zamanlı analitik:** Kafka + Flink ile saniyeler içinde güncellenen paneller ve dolandırıcılık modelleri yaygınlaşıyor.
    - **Ücretsiz öğrenme ortamları:** Databricks, 2025'te kayıtla kullanılabilen ücretsiz **Free Edition**'ı duyurdu. Öğrenciler kurulum yapmadan Spark ve lakehouse araçlarını deneyebiliyor.

## Kariyer araçları

### Kopya kağıdı: PySpark ↔ SQL ↔ pandas

| İşlem | PySpark | SQL (Hive / DuckDB) | pandas |
|---|---|---|---|
| Oku | `spark.read.parquet(yol)` | `FROM read_parquet(...)` / harici tablo | `pd.read_parquet(yol)` |
| Filtre | `df.filter(F.col("il") == "Sinop")` | `WHERE il = 'Sinop'` | `df[df.il == "Sinop"]` |
| Grupla | `df.groupBy("il").agg(F.sum("tutar_tl"))` | `GROUP BY il` | `df.groupby("il")["tutar_tl"].sum()` |
| Sırala | `.orderBy(F.desc("ciro"))` | `ORDER BY ciro DESC` | `.sort_values("ciro", ascending=False)` |
| Sayı | `df.count()` | `COUNT(*)` | `len(df)` |
| Yaz | `df.write.partitionBy("ay").parquet(yol)` | `COPY ... TO ... (PARTITION_BY ay)` | `df.to_parquet(yol, partition_cols=["ay"])` |
| Plan | `df.explain()` | `EXPLAIN SELECT ...` | — |

??? question "Mülakat soruları"

    ??? question "Spark'ta dönüşüm (transformation) ve eylem (action) farkı nedir?"
        `filter`, `groupBy`, `select` gibi dönüşümler tembeldir. Hemen çalışmazlar, yalnızca bir yürütme planı oluştururlar. `show`, `count`, `write` gibi eylemler ise planı çalıştırır. Bu yaklaşım, Spark'ın planı en iyileştirmesine izin verir. Örneğin filtreyi veriyi okumadan önce uygular.

    ??? question "CSV yerine neden Parquet tercih edilir?"
        Parquet sütunlu bir biçimdir: sorgu yalnızca gereken sütunları okur, veri tipi bilgisini saklar ve çok daha iyi sıkıştırılır. Ayrıca istatistikleri sayesinde gereksiz veri bloklarını atlayabilir. Sonuç olarak dosya daha küçük, sorgu daha hızlıdır.

    ??? question "'Shuffle' nedir, neden pahalıdır?"
        `groupBy` veya `join` gibi işlemlerde aynı anahtara sahip kayıtların aynı makinede toplanması gerekir. Bu, veriyi ağ üzerinden makineler arasında yeniden dağıtmak demektir. Ağ ve disk kullanımı nedeniyle Spark işlerinde en pahalı adımdır. İyi bölümleme ve küçük tabloların yayımlanması (*broadcast join*) shuffle'ı azaltır.

    ??? question "Bir veri 10 GB. Spark kümesi kurmalı mıyım?"
        Büyük olasılıkla hayır. 10 GB, modern bir dizüstü bilgisayarda DuckDB veya Polars ile rahatça işlenir. Küme, verinin tek makineye sığmadığı, sürekli büyüdüğü veya akış işleme gerektiği durumlarda anlamlıdır.

??? note "Sertifika ve ücretsiz eğitim"

    - **Databricks Free Edition** ve **Databricks Academy** ücretsiz eğitimleri. Sertifikalar: *Databricks Certified Data Engineer Associate*, *Data Analyst Associate*.
    - **Confluent** (Kafka) ücretsiz eğitimleri.
    - **DuckDB** belgeleri ve ücretsiz *DuckDB in Action* örnekleri.

??? note "Portfolyo projesi önerisi"

    > **"Küçük Veri, Büyük Veri Karşılaştırması":** 1, 5, 20 ve 50 milyon satırla pandas, DuckDB, Polars ve PySpark'ın aynı sorgudaki sürelerini ve bellek kullanımlarını ölçün. Sonuçları grafikle gösterin ve "hangi boyutta hangi araç" önerisini yazın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (12)"

    **Akademik**

    - Zaharia, M. ve diğ. (2016). Apache Spark: A Unified Engine for Big Data Processing. *Communications of the ACM, 59*(11), 56–65. <https://doi.org/10.1145/2934664>
    - Armbrust, M., Ghodsi, A., Xin, R. ve Zaharia, M. (2021). Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics. *CIDR 2021*. <https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf>
    - Raasveldt, M. ve Mühleisen, H. (2019). DuckDB: an Embeddable Analytical Database. *SIGMOD '19*, 1981–1984. <https://doi.org/10.1145/3299869.3320212>
    - Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly.

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - Apache Spark. *PySpark belgeleri*. <https://spark.apache.org/docs/latest/api/python/>
    - Apache Hive. *Language Manual*. <https://cwiki.apache.org/confluence/display/Hive/LanguageManual>
    - DuckDB. *Parquet ve Hive bölümleme*. <https://duckdb.org/docs/stable/data/partitioning/hive_partitioning>
    - Databricks (2025). *Introducing Databricks Free Edition*. <https://www.databricks.com/blog/introducing-databricks-free-edition>
    - Apache Iceberg. <https://iceberg.apache.org> · Delta Lake. <https://delta.io>

    **Uygulayıcı deneyimi**

    - Chambers, B. ve Zaharia, M. (2018). *Spark: The Definitive Guide*. O'Reilly.
    - Damji, J. S., Wenig, B., Das, T. ve Lee, D. (2020). *Learning Spark* (2. baskı). O'Reilly. (Databricks'ten ücretsiz e-kitap olarak da dağıtılır.)
    - Reis, J. ve Housley, M. (2022). *Fundamentals of Data Engineering*. O'Reilly.
