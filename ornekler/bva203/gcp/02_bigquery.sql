-- BVA203 · Google BigQuery: Cloud Storage'daki Parquet'i harici tablo olarak sorgulama
-- test: atla  (Google Cloud hesabı gerektirir) · BigQuery Studio'da çalıştırın.

CREATE OR REPLACE EXTERNAL TABLE karadeniz.olaylar
WITH PARTITION COLUMNS (ay STRING)
OPTIONS (
  format = 'PARQUET',
  uris = ['gs://karadeniz-olaylar-ADINIZ/olaylar/*'],
  hive_partition_uri_prefix = 'gs://karadeniz-olaylar-ADINIZ/olaylar'
);

-- BigQuery'de "/" her zaman ondalıklı sonuç verir; COUNTIF koşullu sayımı kısaltır.
SELECT il,
       COUNTIF(olay_tipi = 'goruntuleme')                          AS goruntuleme,
       COUNTIF(olay_tipi = 'satin_alma')                           AS satin_alma,
       ROUND(SUM(tutar_tl), 0)                                     AS ciro_tl,
       ROUND(100 * COUNTIF(olay_tipi = 'satin_alma') / COUNTIF(olay_tipi = 'goruntuleme'), 2) AS donusum_yuzde
FROM karadeniz.olaylar
GROUP BY il
ORDER BY ciro_tl DESC
LIMIT 5;
