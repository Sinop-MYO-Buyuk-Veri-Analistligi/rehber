-- BVA112 · İlişkisel şema, veri yükleme ve analitik sorgu (MySQL 8 / MariaDB 10.6+)
-- motor: mysql
-- Çalıştırma (depo kök klasöründen):
--   mysql --local-infile=1 -u KULLANICI -p karadeniz < ornekler/bva112/mysql/il_kategori_analizi.sql
-- Not: Sunucuda local_infile açık olmalıdır (SET GLOBAL local_infile = 1;)

SET NAMES utf8mb4;

-- 1) Şema
DROP TABLE IF EXISTS siparis_kalemleri, siparisler, urunler, musteriler;

CREATE TABLE musteriler (
    musteri_id   VARCHAR(5)  PRIMARY KEY,
    sehir        VARCHAR(40) NOT NULL,
    yas          SMALLINT    CHECK (yas BETWEEN 18 AND 100),
    cinsiyet     CHAR(1),
    kayit_tarihi DATE        NOT NULL,
    uyelik       VARCHAR(10) NOT NULL
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4;
CREATE TABLE urunler (
    urun_id              VARCHAR(4)    PRIMARY KEY,
    urun_adi             VARCHAR(60)   NOT NULL,
    kategori             VARCHAR(30)   NOT NULL,
    liste_fiyati_2024_01 DECIMAL(10,2) NOT NULL,
    birim_maliyet_orani  DECIMAL(4,2)  NOT NULL
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4;
CREATE TABLE siparisler (
    siparis_id       VARCHAR(7)  PRIMARY KEY,
    musteri_id       VARCHAR(5)  NOT NULL,
    siparis_tarihi   DATE        NOT NULL,
    kanal            VARCHAR(12) NOT NULL,
    odeme_yontemi    VARCHAR(15) NOT NULL,
    kargo_suresi_gun SMALLINT,
    iade             TINYINT     NOT NULL DEFAULT 0,
    FOREIGN KEY (musteri_id) REFERENCES musteriler(musteri_id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4;
CREATE TABLE siparis_kalemleri (
    siparis_id    VARCHAR(7)    NOT NULL,
    urun_id       VARCHAR(4)    NOT NULL,
    adet          SMALLINT      NOT NULL CHECK (adet > 0),
    birim_fiyat   DECIMAL(12,2) NOT NULL,
    indirim_orani DECIMAL(4,2)  NOT NULL,
    satir_tutari  DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (siparis_id) REFERENCES siparisler(siparis_id),
    FOREIGN KEY (urun_id)    REFERENCES urunler(urun_id)
) ENGINE = InnoDB DEFAULT CHARSET = utf8mb4;

-- 2) CSV yükleme (LOCAL: dosya istemci bilgisayarından okunur)
LOAD DATA LOCAL INFILE 'ornekler/veri/musteriler.csv' INTO TABLE musteriler
  CHARACTER SET utf8mb4 FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' IGNORE 1 LINES;
LOAD DATA LOCAL INFILE 'ornekler/veri/urunler.csv' INTO TABLE urunler
  CHARACTER SET utf8mb4 FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' IGNORE 1 LINES;
LOAD DATA LOCAL INFILE 'ornekler/veri/siparisler.csv' INTO TABLE siparisler
  CHARACTER SET utf8mb4 FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' IGNORE 1 LINES;
LOAD DATA LOCAL INFILE 'ornekler/veri/siparis_kalemleri.csv' INTO TABLE siparis_kalemleri
  CHARACTER SET utf8mb4 FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' IGNORE 1 LINES;

-- 3) İndeks (MySQL yabancı anahtar sütunlarına otomatik indeks ekler; tarih için ayrıca ekliyoruz)
CREATE INDEX ix_siparis_tarih ON siparisler (siparis_tarihi);

-- 4) Analitik sorgu: 2025'te her ilin en çok ciro getiren kategorisi (ilk 5 il)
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
SELECT il, kategori, ROUND(ciro, 0) AS ciro_tl, ROUND(100 * pay, 1) AS il_icindeki_pay_yuzde
FROM sirali
WHERE sira = 1
ORDER BY ciro DESC
LIMIT 5;
