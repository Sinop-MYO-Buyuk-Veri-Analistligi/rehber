-- BVA106 · 5 milyon olayda il bazında dönüşüm ve ciro özeti (Apache Hive, HiveQL)
-- test: atla  (Hadoop/Hive kümesi gerektirir; aynı sorgu hql_spark_ile_calistir.py ile Spark'ın Hive uyumlu motorunda test edildi)
-- Parquet klasörünü HDFS'e kopyalayın:  hdfs dfs -put ornekler/bva106/veri_buyuk/olaylar /veri/olaylar

-- 1) Harici tablo: veri yerinde kalır, Hive yalnızca "şemayı" (yapıyı) tanımlar (schema-on-read)
CREATE EXTERNAL TABLE IF NOT EXISTS olaylar (
  olay_zamani TIMESTAMP,
  musteri_no  BIGINT,
  il          STRING,
  kategori    STRING,
  olay_tipi   STRING,
  tutar_tl    DOUBLE
)
PARTITIONED BY (ay STRING)
STORED AS PARQUET
LOCATION '/veri/olaylar';

-- 2) Klasördeki ay=YYYY-MM bölümlerini tabloya tanıt
MSCK REPAIR TABLE olaylar;

-- 3) Sorgu: SQL bilen herkes büyük veriyi sorgulayabilir
SELECT il,
       SUM(CASE WHEN olay_tipi = 'goruntuleme' THEN 1 ELSE 0 END) AS goruntuleme,
       SUM(CASE WHEN olay_tipi = 'satin_alma'  THEN 1 ELSE 0 END) AS satin_alma,
       ROUND(SUM(tutar_tl), 0)                                    AS ciro_tl,
       ROUND(100 * SUM(CASE WHEN olay_tipi = 'satin_alma' THEN 1 ELSE 0 END)
                 / SUM(CASE WHEN olay_tipi = 'goruntuleme' THEN 1 ELSE 0 END), 2) AS donusum_yuzde
FROM olaylar
GROUP BY il
ORDER BY ciro_tl DESC
LIMIT 5;
