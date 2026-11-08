# BVA102 · RFM analizi ve k-ortalamalar ile müşteri segmentasyonu (R)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva102/r/rfm_kumeleme.R

suppressPackageStartupMessages(library(dplyr))
ANALIZ_TARIHI <- as.Date("2025-12-31")
K <- 4

# 1) RFM tablosunu oluştur
siparisler <- read.csv("ornekler/veri/siparisler.csv")
kalemler <- read.csv("ornekler/veri/siparis_kalemleri.csv")
tutar <- kalemler |> group_by(siparis_id) |> summarise(satir_tutari = sum(satir_tutari))
rfm <- siparisler |>
  inner_join(tutar, by = "siparis_id") |>
  group_by(musteri_id) |>
  summarise(recency = as.numeric(ANALIZ_TARIHI - max(as.Date(siparis_tarihi))),
            frequency = n(),
            monetary = sum(satir_tutari)) |>
  arrange(musteri_id)

# 2) Ön işleme: log(1+x) ve standartlaştırma
X <- scale(log1p(as.matrix(rfm[, c("recency", "frequency", "monetary")])))

# 3) k-ortalamalar: Python ile aynı yüzdelik başlangıç merkezleri ve Lloyd algoritması
baslangic <- apply(X, 2, quantile, probs = c(0.125, 0.375, 0.625, 0.875))
model <- kmeans(X, centers = baslangic, algorithm = "Lloyd", iter.max = 300)
rfm$kume <- model$cluster

# 4) Kümeleri profille
profil <- rfm |>
  group_by(kume) |>
  summarise(musteri = n(), recency = median(recency), frequency = median(frequency),
            monetary = round(median(monetary))) |>
  arrange(desc(monetary))
print(as.data.frame(profil))
cat("\nToplam müşteri:", nrow(rfm), "\n")
