-- Kısa Yollar · Sık yapılan 10 işin SQL karşılığı (DuckDB; çoğu PostgreSQL'de aynen çalışır)
-- motor: duckdb
-- Çalıştırma (depo kökünden): duckdb < ornekler/kisa_yollar/kisa_yollar.sql
-- Bölüm işaretleri (--8<--) rehber sayfasının bu dosyadan parça almasını sağlar.

-- --8<-- [start:kurulum]
CREATE OR REPLACE VIEW musteriler_ham   AS SELECT * FROM read_csv_auto('ornekler/veri/musteriler_ham.csv');
CREATE OR REPLACE VIEW musteriler       AS SELECT * FROM read_csv_auto('ornekler/veri/musteriler.csv');
CREATE OR REPLACE VIEW urunler          AS SELECT * FROM read_csv_auto('ornekler/veri/urunler.csv');
CREATE OR REPLACE VIEW siparisler       AS SELECT * FROM read_csv_auto('ornekler/veri/siparisler.csv');
CREATE OR REPLACE VIEW siparis_kalemleri AS SELECT * FROM read_csv_auto('ornekler/veri/siparis_kalemleri.csv');
-- --8<-- [end:kurulum]

-- --8<-- [start:g1]
SELECT ROUND(AVG(CASE WHEN yas IS NULL THEN 1 ELSE 0 END), 4) AS yas_eksik_orani
FROM musteriler_ham;
-- --8<-- [end:g1]

-- --8<-- [start:g2]
SELECT COUNT(*) - COUNT(DISTINCT musteri_id) AS kopya_kayit
FROM musteriler_ham;
-- --8<-- [end:g2]

-- --8<-- [start:g3]
SELECT kanal,
       COUNT(*)            AS siparis,
       ROUND(AVG(iade), 3) AS iade_orani
FROM siparisler
GROUP BY kanal
ORDER BY kanal;
-- --8<-- [end:g3]

-- --8<-- [start:g4]
SELECT odeme_yontemi,
       ROUND(COUNT(*) * 1.0 / SUM(COUNT(*)) OVER (), 3) AS pay
FROM siparisler
GROUP BY odeme_yontemi
ORDER BY pay DESC;
-- --8<-- [end:g4]

-- --8<-- [start:g5]
SELECT s.*, m.sehir
FROM siparisler s
LEFT JOIN musteriler m USING (musteri_id);
-- --8<-- [end:g5]

-- --8<-- [start:g6]
SELECT DATE_TRUNC('month', siparis_tarihi) AS ay,
       COUNT(*)                            AS siparis
FROM siparisler
GROUP BY ay
ORDER BY ay;
-- --8<-- [end:g6]

-- --8<-- [start:g7]
SELECT kategori, urun_adi, adet
FROM (
  SELECT u.kategori, u.urun_adi, SUM(k.adet) AS adet,
         ROW_NUMBER() OVER (PARTITION BY u.kategori
                            ORDER BY SUM(k.adet) DESC) AS sira
  FROM siparis_kalemleri k
  JOIN urunler u USING (urun_id)
  GROUP BY u.kategori, u.urun_adi
) t
WHERE sira <= 3
ORDER BY kategori, adet DESC;
-- --8<-- [end:g7]

-- --8<-- [start:g8]
SELECT CASE WHEN kargo_suresi_gun > 3 THEN 'Geç' ELSE 'Zamanında' END AS teslimat,
       COUNT(*) AS siparis
FROM siparisler
GROUP BY teslimat
ORDER BY teslimat;
-- --8<-- [end:g8]

-- --8<-- [start:g9]
WITH aylik AS (
  SELECT DATE_TRUNC('month', siparis_tarihi) AS ay, COUNT(*) AS siparis
  FROM siparisler
  GROUP BY ay
)
SELECT ay, siparis,
       ROUND(siparis * 1.0 / LAG(siparis) OVER (ORDER BY ay) - 1, 3) AS degisim
FROM aylik
ORDER BY ay;
-- --8<-- [end:g9]

-- --8<-- [start:g10]
WITH tutar AS (
  SELECT siparis_id, SUM(satir_tutari) AS t
  FROM siparis_kalemleri
  GROUP BY siparis_id
),
sinir AS (
  SELECT percentile_cont(0.25) WITHIN GROUP (ORDER BY t) AS q1,
         percentile_cont(0.75) WITHIN GROUP (ORDER BY t) AS q3
  FROM tutar
)
SELECT COUNT(*) AS aykiri_siparis
FROM tutar, sinir
WHERE t > q3 + 1.5 * (q3 - q1);
-- --8<-- [end:g10]
