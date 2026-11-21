# Kısa Yollar · Sık yapılan 10 işin R (dplyr) karşılığı.
# Sonuçlar, Python ve SQL çözümlerinin verdiği değerlerle karşılaştırılır.
# Çalıştırma (depo kökünden): Rscript ornekler/kisa_yollar/kisa_yollar.R

suppressPackageStartupMessages({
  library(dplyr)
  library(readr)
  library(lubridate)
})

veri <- "ornekler/veri/"
oku <- function(ad) read_csv(paste0(veri, ad, ".csv"), show_col_types = FALSE)
musteriler_ham <- oku("musteriler_ham")
musteriler <- oku("musteriler")
urunler <- oku("urunler")
siparisler <- oku("siparisler")
kalemler <- oku("siparis_kalemleri")

# 1) Eksik değer oranı
# --8<-- [start:g1]
eksik <- musteriler_ham |> summarise(across(everything(), ~ mean(is.na(.x))))
# --8<-- [end:g1]
stopifnot(round(eksik$yas, 4) == 0.0246)

# 2) Kopya kayıt sayısı
# --8<-- [start:g2]
kopya <- sum(duplicated(musteriler_ham$musteri_id))
# --8<-- [end:g2]
stopifnot(kopya == 20)

# 3) Gruplu özet
# --8<-- [start:g3]
ozet <- siparisler |>
  group_by(kanal) |>
  summarise(siparis = n(), iade_orani = round(mean(iade), 3))
# --8<-- [end:g3]
stopifnot(ozet$siparis == c(5252, 2791, 3060), ozet$iade_orani == c(0.098, 0.104, 0.097))

# 4) Yüzde dağılım
# --8<-- [start:g4]
pay <- siparisler |> count(odeme_yontemi) |> mutate(pay = round(n / sum(n), 3))
# --8<-- [end:g4]
stopifnot(pay$pay[pay$odeme_yontemi == "Kredi Kartı"] == 0.565)

# 5) Sol birleştirme (LEFT JOIN)
# --8<-- [start:g5]
birlesik <- siparisler |>
  left_join(select(musteriler, musteri_id, sehir),
            by = "musteri_id", relationship = "many-to-one")
# --8<-- [end:g5]
stopifnot(nrow(birlesik) == 11103, sum(is.na(birlesik$sehir)) == 0)

# 6) Aylık toplam
# --8<-- [start:g6]
aylik <- siparisler |> count(ay = floor_date(siparis_tarihi, "month"), name = "siparis")
# --8<-- [end:g6]
stopifnot(head(aylik$siparis, 3) == c(281, 241, 318))

# 7) Grup içinde ilk 3
# --8<-- [start:g7]
ilk3 <- kalemler |>
  inner_join(urunler, by = "urun_id") |>
  group_by(kategori, urun_adi) |>
  summarise(adet = sum(adet), .groups = "drop") |>
  slice_max(adet, n = 3, by = kategori, with_ties = FALSE)
# --8<-- [end:g7]
stopifnot(nrow(ilk3) == 18)

# 8) Koşullu sütun
# --8<-- [start:g8]
siparisler <- siparisler |>
  mutate(teslimat = if_else(kargo_suresi_gun > 3, "Geç", "Zamanında"))
# --8<-- [end:g8]
stopifnot(sum(siparisler$teslimat == "Geç") == 4501)

# 9) Bir önceki döneme göre yüzde değişim
# --8<-- [start:g9]
aylik <- aylik |> mutate(degisim = round(siparis / lag(siparis) - 1, 3))
# --8<-- [end:g9]
stopifnot(aylik$degisim[2:3] == c(-0.142, 0.320))

# 10) Aykırı değer (IQR kuralı)
# --8<-- [start:g10]
tutar <- kalemler |> group_by(siparis_id) |> summarise(t = sum(satir_tutari))
q <- quantile(tutar$t, c(0.25, 0.75))
aykiri <- sum(tutar$t > q[2] + 1.5 * (q[2] - q[1]))
# --8<-- [end:g10]
stopifnot(aykiri == 743)

cat("R (dplyr) sonuçları Python ve SQL ile aynı.\n")
print(ozet)
