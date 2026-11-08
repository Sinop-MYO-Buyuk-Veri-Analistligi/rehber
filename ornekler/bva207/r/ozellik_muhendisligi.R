# BVA207 · Özellik mühendisliği: ham işlemlerden müşteri özellikleri (R + dplyr)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva207/r/ozellik_muhendisligi.R

suppressPackageStartupMessages(library(dplyr))
SON90 <- as.Date("2025-10-02"); ONCEKI90 <- as.Date("2025-07-04")

s <- read.csv("ornekler/veri/siparisler.csv") |> mutate(tarih = as.Date(siparis_tarihi))
k <- read.csv("ornekler/veri/siparis_kalemleri.csv")
u <- read.csv("ornekler/veri/urunler.csv")

sip <- k |>
  group_by(siparis_id) |>
  summarise(tutar = sum(satir_tutari), indirim = mean(indirim_orani)) |>
  inner_join(s, by = "siparis_id") |>
  filter(tarih <= as.Date("2025-12-31"))

yeni <- sip |>
  group_by(musteri_id) |>
  summarise(
    siparis_son90 = sum(tarih > SON90),
    harcama_son90 = round(sum(tutar[tarih > SON90]), 2),
    siparis_egilimi = round((sum(tarih > SON90) + 1) / (sum(tarih > ONCEKI90 & tarih <= SON90) + 1), 3),
    ort_indirim = round(mean(indirim), 4),
    kasim_payi = round(mean(as.integer(format(tarih, "%m")) == 11), 3),
    ort_siparis_araligi = round(if (n() > 1) as.numeric(max(tarih) - min(tarih)) / (n() - 1) else 365, 1)
  )
cesit <- k |>
  inner_join(select(s, siparis_id, musteri_id), by = "siparis_id") |>
  inner_join(select(u, urun_id, kategori), by = "urun_id") |>
  group_by(musteri_id) |> summarise(kategori_cesitliligi = n_distinct(kategori))
yeni <- inner_join(yeni, cesit, by = "musteri_id")

# SQL çıktısıyla karşılaştır (önce Python örneği veya SQL dosyası çalıştırılmış olmalı)
sql <- read.csv("ornekler/bva207/ozellikler_sql.csv")
ortak <- inner_join(yeni, sql, by = "musteri_id", suffix = c("_r", "_sql"))
cat(sprintf("R ve SQL özellikleri: %d müşteri, en büyük fark (harcama_son90) = %.4f\n",
            nrow(ortak), max(abs(ortak$harcama_son90_r - ortak$harcama_son90_sql))))
print(summary(select(yeni, siparis_son90, siparis_egilimi, kategori_cesitliligi, kasim_payi)))
