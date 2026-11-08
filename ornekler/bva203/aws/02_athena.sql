-- BVA203 · AWS Athena (Trino tabanlı SQL): S3'teki Parquet'i sunucusuz sorgulama
-- test: atla  (AWS hesabı gerektirir) · Athena konsolunda sırayla çalıştırın.

CREATE DATABASE IF NOT EXISTS karadeniz;

CREATE EXTERNAL TABLE IF NOT EXISTS karadeniz.olaylar (
  olay_zamani timestamp,
  musteri_no  bigint,
  il          string,
  kategori    string,
  olay_tipi   string,
  tutar_tl    double
)
PARTITIONED BY (ay string)
STORED AS PARQUET
LOCATION 's3://karadeniz-olaylar-ADINIZ/olaylar/';

MSCK REPAIR TABLE karadeniz.olaylar;   -- ay=YYYY-MM klasörlerini bölüm olarak tanıt

-- Not: Trino'da tam sayı / tam sayı = tam sayıdır; oranı doğru hesaplamak için double'a çeviriyoruz.
SELECT il,
       SUM(CASE WHEN olay_tipi = 'goruntuleme' THEN 1 ELSE 0 END) AS goruntuleme,
       SUM(CASE WHEN olay_tipi = 'satin_alma'  THEN 1 ELSE 0 END) AS satin_alma,
       ROUND(SUM(tutar_tl), 0)                                    AS ciro_tl,
       ROUND(100.0 * CAST(SUM(CASE WHEN olay_tipi = 'satin_alma' THEN 1 ELSE 0 END) AS double)
                   / SUM(CASE WHEN olay_tipi = 'goruntuleme' THEN 1 ELSE 0 END), 2) AS donusum_yuzde
FROM karadeniz.olaylar
GROUP BY il
ORDER BY ciro_tl DESC
LIMIT 5;
