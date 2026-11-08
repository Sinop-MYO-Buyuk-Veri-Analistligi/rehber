-- BVA112 · İlişkisel şema, veri yükleme ve analitik sorgu (Microsoft SQL Server 2019+ / T-SQL)
-- test: atla  (SQL Server gerektirir; ücretsiz Developer veya Express sürümüyle ya da Docker ile çalıştırın)
-- Çalıştırma: SQL Server Management Studio (SSMS) veya VS Code mssql eklentisinde bu dosyayı açıp yürütün.
-- BULK INSERT dosyayı SUNUCUNUN diskinden okur: DOSYA_KLASORU değerini kendi yolunuzla değiştirin.

IF DB_ID('karadeniz') IS NULL CREATE DATABASE karadeniz;
GO
USE karadeniz;
GO

-- 1) Şema
DROP TABLE IF EXISTS siparis_kalemleri, siparisler, urunler, musteriler;

CREATE TABLE musteriler (
    musteri_id   VARCHAR(5)    PRIMARY KEY,
    sehir        NVARCHAR(40)  NOT NULL,
    yas          SMALLINT      CHECK (yas BETWEEN 18 AND 100),
    cinsiyet     CHAR(1),
    kayit_tarihi DATE          NOT NULL,
    uyelik       NVARCHAR(10)  NOT NULL
);
CREATE TABLE urunler (
    urun_id              VARCHAR(4)    PRIMARY KEY,
    urun_adi             NVARCHAR(60)  NOT NULL,
    kategori             NVARCHAR(30)  NOT NULL,
    liste_fiyati_2024_01 DECIMAL(10,2) NOT NULL,
    birim_maliyet_orani  DECIMAL(4,2)  NOT NULL
);
CREATE TABLE siparisler (
    siparis_id       VARCHAR(7)    PRIMARY KEY,
    musteri_id       VARCHAR(5)    NOT NULL REFERENCES musteriler(musteri_id),
    siparis_tarihi   DATE          NOT NULL,
    kanal            NVARCHAR(12)  NOT NULL,
    odeme_yontemi    NVARCHAR(15)  NOT NULL,
    kargo_suresi_gun SMALLINT,
    iade             BIT           NOT NULL DEFAULT 0
);
CREATE TABLE siparis_kalemleri (
    siparis_id    VARCHAR(7)    NOT NULL REFERENCES siparisler(siparis_id),
    urun_id       VARCHAR(4)    NOT NULL REFERENCES urunler(urun_id),
    adet          SMALLINT      NOT NULL CHECK (adet > 0),
    birim_fiyat   DECIMAL(12,2) NOT NULL,
    indirim_orani DECIMAL(4,2)  NOT NULL,
    satir_tutari  DECIMAL(12,2) NOT NULL
);
GO

-- 2) CSV yükleme (SQL Server 2017+ FORMAT = 'CSV' ve UTF-8 kod sayfası 65001'i destekler)
DECLARE @DOSYA_KLASORU NVARCHAR(200) = N'C:\Rehber\ornekler\veri\';
DECLARE @sql NVARCHAR(MAX) = N'';
SELECT @sql = @sql + N'BULK INSERT ' + t + N' FROM ''' + @DOSYA_KLASORU + t + N'.csv'' '
            + N'WITH (FORMAT = ''CSV'', FIRSTROW = 2, CODEPAGE = ''65001'', TABLOCK);'
FROM (VALUES ('musteriler'), ('urunler'), ('siparisler'), ('siparis_kalemleri')) AS v(t);
EXEC sp_executesql @sql;
GO

-- 3) İndeksler
CREATE INDEX ix_kalem_siparis ON siparis_kalemleri (siparis_id);
CREATE INDEX ix_siparis_tarih ON siparisler (siparis_tarihi);
GO

-- 4) Analitik sorgu: T-SQL'de LIMIT yerine TOP kullanılır
WITH kategori_ciro AS (
    SELECT m.sehir AS il, u.kategori, SUM(k.satir_tutari) AS ciro
    FROM siparis_kalemleri k
    JOIN siparisler s ON s.siparis_id = k.siparis_id
    JOIN musteriler m ON m.musteri_id = s.musteri_id
    JOIN urunler    u ON u.urun_id    = k.urun_id
    WHERE s.siparis_tarihi >= '2025-01-01' AND s.siparis_tarihi < '2026-01-01'
    GROUP BY m.sehir, u.kategori
), sirali AS (
    SELECT il, kategori, ciro,
           RANK() OVER (PARTITION BY il ORDER BY ciro DESC) AS sira,
           ciro / SUM(ciro) OVER (PARTITION BY il)          AS pay
    FROM kategori_ciro
)
SELECT TOP (5) il, kategori, ROUND(ciro, 0) AS ciro_tl, ROUND(100 * pay, 1) AS il_icindeki_pay_yuzde
FROM sirali
WHERE sira = 1
ORDER BY ciro DESC;
