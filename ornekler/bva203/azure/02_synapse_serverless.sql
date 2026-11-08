-- BVA203 · Azure Synapse Analytics sunucusuz (serverless) SQL havuzu: Data Lake'teki Parquet'i sorgulama
-- test: atla  (Azure hesabı gerektirir) · Synapse Studio > Develop > SQL script > "Built-in" havuzunda çalıştırın.
-- Microsoft Fabric'te aynı veri bir Lakehouse'a yüklenip SQL analytics endpoint ile benzer biçimde sorgulanır.

SELECT TOP 5
       il,
       SUM(CASE WHEN olay_tipi = 'goruntuleme' THEN 1 ELSE 0 END) AS goruntuleme,
       SUM(CASE WHEN olay_tipi = 'satin_alma'  THEN 1 ELSE 0 END) AS satin_alma,
       ROUND(SUM(tutar_tl), 0)                                    AS ciro_tl,
       ROUND(100.0 * SUM(CASE WHEN olay_tipi = 'satin_alma' THEN 1 ELSE 0 END)
                   / SUM(CASE WHEN olay_tipi = 'goruntuleme' THEN 1 ELSE 0 END), 2) AS donusum_yuzde
FROM OPENROWSET(
        BULK 'https://karadenizolaylarADINIZ.dfs.core.windows.net/veri/olaylar/ay=*/*.parquet',
        FORMAT = 'PARQUET'
     ) AS olaylar
GROUP BY il
ORDER BY ciro_tl DESC;
