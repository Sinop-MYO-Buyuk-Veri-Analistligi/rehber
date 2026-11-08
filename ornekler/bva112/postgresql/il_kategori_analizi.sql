-- BVA112 · İlişkisel şema, veri yükleme ve analitik sorgu (PostgreSQL)
-- motor: postgresql
-- Çalıştırma (depo kök klasöründen):  psql -d karadeniz -f ornekler/bva112/postgresql/il_kategori_analizi.sql

-- 1) Şema: birincil anahtar (PK) ve yabancı anahtar (FK) ile ilişkiler
DROP TABLE IF EXISTS siparis_kalemleri, siparisler, urunler, musteriler;

CREATE TABLE musteriler (
    musteri_id   VARCHAR(5)  PRIMARY KEY,
    sehir        VARCHAR(40) NOT NULL,
    yas          SMALLINT    CHECK (yas BETWEEN 18 AND 100),
    cinsiyet     CHAR(1),
    kayit_tarihi DATE        NOT NULL,
    uyelik       VARCHAR(10) NOT NULL
);
CREATE TABLE urunler (
    urun_id              VARCHAR(4)    PRIMARY KEY,
    urun_adi             VARCHAR(60)   NOT NULL,
    kategori             VARCHAR(30)   NOT NULL,
    liste_fiyati_2024_01 NUMERIC(10,2) NOT NULL,
    birim_maliyet_orani  NUMERIC(4,2)  NOT NULL
);
CREATE TABLE siparisler (
    siparis_id       VARCHAR(7)  PRIMARY KEY,
    musteri_id       VARCHAR(5)  NOT NULL REFERENCES musteriler(musteri_id),
    siparis_tarihi   DATE        NOT NULL,
    kanal            VARCHAR(12) NOT NULL,
    odeme_yontemi    VARCHAR(15) NOT NULL,
    kargo_suresi_gun SMALLINT,
    iade             SMALLINT    NOT NULL DEFAULT 0
);
CREATE TABLE siparis_kalemleri (
    siparis_id    VARCHAR(7)    NOT NULL REFERENCES siparisler(siparis_id),
    urun_id       VARCHAR(4)    NOT NULL REFERENCES urunler(urun_id),
    adet          SMALLINT      NOT NULL CHECK (adet > 0),
    birim_fiyat   NUMERIC(12,2) NOT NULL,
    indirim_orani NUMERIC(4,2)  NOT NULL,
    satir_tutari  NUMERIC(12,2) NOT NULL
);

-- 2) CSV yükleme (\copy istemci tarafında çalışır; yol, psql'i çalıştırdığınız klasöre göredir)
\copy musteriler FROM 'ornekler/veri/musteriler.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy urunler FROM 'ornekler/veri/urunler.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy siparisler FROM 'ornekler/veri/siparisler.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')
\copy siparis_kalemleri FROM 'ornekler/veri/siparis_kalemleri.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8')

-- 3) İndeksler: sık birleştirilen ve filtrelenen sütunlara
CREATE INDEX ix_kalem_siparis ON siparis_kalemleri (siparis_id);
CREATE INDEX ix_siparis_tarih ON siparisler (siparis_tarihi);

-- 4) Analitik sorgu: 2025'te her ilin en çok ciro getiren kategorisi (ciroya göre ilk 5 il)
WITH kategori_ciro AS (
    SELECT m.sehir AS il, u.kategori, SUM(k.satir_tutari) AS ciro
    FROM siparis_kalemleri k
    JOIN siparisler s ON s.siparis_id = k.siparis_id
    JOIN musteriler m ON m.musteri_id = s.musteri_id
    JOIN urunler    u ON u.urun_id    = k.urun_id
    WHERE s.siparis_tarihi >= DATE '2025-01-01' AND s.siparis_tarihi < DATE '2026-01-01'
    GROUP BY m.sehir, u.kategori
), sirali AS (
    SELECT il, kategori, ciro,
           RANK() OVER (PARTITION BY il ORDER BY ciro DESC) AS sira,
           ciro / SUM(ciro) OVER (PARTITION BY il)          AS pay
    FROM kategori_ciro
)
SELECT il, kategori, ROUND(ciro, 0) AS ciro_tl, ROUND(100 * pay, 1) AS il_icindeki_pay_yuzde
FROM sirali
WHERE sira = 1
ORDER BY ciro DESC
LIMIT 5;
