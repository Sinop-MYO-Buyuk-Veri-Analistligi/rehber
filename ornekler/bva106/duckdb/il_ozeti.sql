-- BVA106 · 5 milyon olayda il bazında dönüşüm ve ciro özeti (DuckDB)
-- motor: duckdb · test: yavas
-- Çalıştırma: duckdb -c ".read ornekler/bva106/duckdb/il_ozeti.sql"
--   veya Python: python -c "import duckdb; print(duckdb.sql(open('ornekler/bva106/duckdb/il_ozeti.sql').read()))"
-- DuckDB tek bir dosya/kütüphanedir; sunucu kurulumu gerektirmez ve Parquet'i doğrudan sorgular.

SELECT il,
       COUNT(*) FILTER (WHERE olay_tipi = 'goruntuleme') AS goruntuleme,
       COUNT(*) FILTER (WHERE olay_tipi = 'satin_alma')  AS satin_alma,
       ROUND(SUM(tutar_tl), 0)                            AS ciro_tl,
       ROUND(100.0 * COUNT(*) FILTER (WHERE olay_tipi = 'satin_alma')
                   / COUNT(*) FILTER (WHERE olay_tipi = 'goruntuleme'), 2) AS donusum_yuzde
FROM read_parquet('ornekler/bva106/veri_buyuk/olaylar/*/*.parquet', hive_partitioning = true)
GROUP BY il
ORDER BY ciro_tl DESC
LIMIT 5;
