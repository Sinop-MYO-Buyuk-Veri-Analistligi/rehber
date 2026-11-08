# BVA103 · Veri temizleme ve keşifsel analiz (R + tidyverse)
# Soru: Hangi yaş grubu ve hangi bölge müşteri başına daha çok harcıyor?
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva103/r/veri_temizleme_ve_kesif.R

suppressPackageStartupMessages({
  library(dplyr)
  library(readr)
  library(stringi)
  library(lubridate)
})

VERI <- "ornekler/veri/"

# Türkçe harf ve büyük-küçük harf farklarını yok sayan karşılaştırma anahtarı
anahtar <- function(x) tolower(stri_trans_general(trimws(x), "Latin-ASCII"))

# 1) Ham veriyi oku ve tanı koy
ham <- read_csv(paste0(VERI, "musteriler_ham.csv"), show_col_types = FALSE, trim_ws = FALSE,
                col_types = cols(.default = col_character()))
cat("Ham veri:", nrow(ham), "satır\n")
print(colSums(is.na(ham))[colSums(is.na(ham)) > 0])

# 2) Temizlik adımları
iller <- read_csv(paste0(VERI, "iller.csv"), show_col_types = FALSE)
il_sozlugu <- setNames(iller$il, anahtar(iller$il))

df <- distinct(ham)
cat("  - kopya satır silindi:", nrow(ham) - nrow(df), "\n")

yeni_sehir <- unname(il_sozlugu[anahtar(df$sehir)])
cat("  - il adı düzeltildi:", sum(yeni_sehir != df$sehir), "\n")

cat("  - tarih biçimi düzeltildi:", sum(grepl(".", df$kayit_tarihi, fixed = TRUE)), "\n")

df <- df |>
  mutate(
    sehir = yeni_sehir,
    yas = suppressWarnings(as.numeric(yas)),
    yas = if_else(between(yas, 18, 100), yas, NA_real_),
    kayit_tarihi = as.Date(parse_date_time(kayit_tarihi, orders = c("Ymd", "dmY")))
  )
cat("  - geçersiz/eksik yaş:", sum(is.na(df$yas)), "\n")

# 3) Siparişlerle birleştir ve müşteri başına harcamayı hesapla
kalemler <- read_csv(paste0(VERI, "siparis_kalemleri.csv"), show_col_types = FALSE)
siparisler <- read_csv(paste0(VERI, "siparisler.csv"), show_col_types = FALSE)
harcama <- kalemler |>
  inner_join(select(siparisler, siparis_id, musteri_id), by = "siparis_id") |>
  group_by(musteri_id) |>
  summarise(toplam_harcama = sum(satir_tutari), .groups = "drop")

df <- df |>
  left_join(harcama, by = "musteri_id") |>
  mutate(toplam_harcama = coalesce(toplam_harcama, 0)) |>
  left_join(select(iller, il, bolge), by = c("sehir" = "il"))

# 4) Keşifsel analiz: yaş grubu ve bölge özetleri
df <- df |>
  mutate(yas_grubu = cut(yas, breaks = c(17, 24, 34, 44, 54, 100),
                         labels = c("18-24", "25-34", "35-44", "45-54", "55+")))

cat("\nYaş grubuna göre müşteri başına harcama (TL):\n")
df |> filter(!is.na(yas_grubu)) |>
  group_by(yas_grubu) |>
  summarise(musteri = n(), ortalama_harcama = round(mean(toplam_harcama))) |>
  print()

cat("\nBölgeye göre müşteri başına harcama (TL):\n")
df |> group_by(bolge) |>
  summarise(musteri = n(), ortalama_harcama = round(mean(toplam_harcama))) |>
  arrange(desc(ortalama_harcama)) |>
  print()
