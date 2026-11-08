-- BVA207 · Ham sipariş verisinden müşteri düzeyinde özellik üretimi (SQL — DuckDB lehçesi)
-- motor: duckdb
-- Çalıştırma: duckdb -c ".read ornekler/bva207/sql/ozellikler.sql"
-- Çıktı: ornekler/bva207/ozellikler_sql.csv  · Analiz tarihi: 2025-12-31 (bu tarihten sonrası KULLANILMAZ)
-- PostgreSQL'de read_csv yerine tablo adları, DATE_DIFF yerine (tarih2 - tarih1) kullanılır.

COPY (
WITH siparis AS (
    SELECT s.siparis_id, s.musteri_id, CAST(s.siparis_tarihi AS DATE) AS tarih,
           SUM(k.satir_tutari) AS tutar, AVG(k.indirim_orani) AS indirim
    FROM read_csv('ornekler/veri/siparisler.csv') s
    JOIN read_csv('ornekler/veri/siparis_kalemleri.csv') k USING (siparis_id)
    WHERE CAST(s.siparis_tarihi AS DATE) <= DATE '2025-12-31'
    GROUP BY 1, 2, 3
),
kategori AS (
    SELECT s.musteri_id, COUNT(DISTINCT u.kategori) AS kategori_cesitliligi
    FROM read_csv('ornekler/veri/siparisler.csv') s
    JOIN read_csv('ornekler/veri/siparis_kalemleri.csv') k USING (siparis_id)
    JOIN read_csv('ornekler/veri/urunler.csv') u USING (urun_id)
    GROUP BY 1
)
SELECT o.musteri_id,
       DATE_DIFF('day', MAX(o.tarih), DATE '2025-12-31')                             AS recency,
       COUNT(*)                                                                      AS frequency,
       ROUND(SUM(o.tutar), 2)                                                        AS monetary,
       SUM(CASE WHEN o.tarih >  DATE '2025-10-02' THEN 1 ELSE 0 END)                 AS siparis_son90,
       ROUND(SUM(CASE WHEN o.tarih > DATE '2025-10-02' THEN o.tutar ELSE 0 END), 2) AS harcama_son90,
       ROUND((SUM(CASE WHEN o.tarih > DATE '2025-10-02' THEN 1 ELSE 0 END) + 1.0)
           / (SUM(CASE WHEN o.tarih > DATE '2025-07-04' AND o.tarih <= DATE '2025-10-02' THEN 1 ELSE 0 END) + 1.0), 3)
                                                                                     AS siparis_egilimi,
       k.kategori_cesitliligi,
       ROUND(AVG(o.indirim), 4)                                                      AS ort_indirim,
       ROUND(AVG(CASE WHEN MONTH(o.tarih) = 11 THEN 1.0 ELSE 0.0 END), 3)            AS kasim_payi,
       ROUND(CASE WHEN COUNT(*) > 1
                  THEN DATE_DIFF('day', MIN(o.tarih), MAX(o.tarih)) / (COUNT(*) - 1.0)
                  ELSE 365 END, 1)                                                   AS ort_siparis_araligi
FROM siparis o
JOIN kategori k USING (musteri_id)
GROUP BY o.musteri_id, k.kategori_cesitliligi
ORDER BY o.musteri_id
) TO 'ornekler/bva207/ozellikler_sql.csv' (HEADER, DELIMITER ',');
