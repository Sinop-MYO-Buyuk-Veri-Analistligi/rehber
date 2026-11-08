# BVA108 · Aylık ciro tahmini: ETS(A,A,A) üstel düzeltme (R + forecast paketi)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva108/r/satis_tahmini.R

suppressPackageStartupMessages(library(forecast))

gecmis <- read.csv("ornekler/veri/aylik_satis.csv")
gercek <- read.csv("ornekler/veri/aylik_satis_2026_ilk_ceyrek.csv")
seri <- ts(gecmis$ciro_tl, start = c(2024, 1), frequency = 12)

# 1) Model: toplamsal hata (A), toplamsal eğilim (A), toplamsal mevsimsellik (A)
model <- ets(seri, model = "AAA", damped = FALSE)
cat(sprintf("Düzeltme parametreleri: alfa = %.3f, beta = %.3f, gama = %.3f\n",
            model$par["alpha"], model$par["beta"], model$par["gamma"]))

# 2) Üç ay ileri tahmin ve %95 tahmin aralığı
tahmin <- forecast(model, h = 3, level = 95)
sonuc <- data.frame(ay = gercek$ay, tahmin_tl = round(as.numeric(tahmin$mean)),
                    alt_95 = round(as.numeric(tahmin$lower)), ust_95 = round(as.numeric(tahmin$upper)),
                    gercek_tl = gercek$ciro_tl)
sonuc$hata_yuzde <- round(100 * (sonuc$tahmin_tl - sonuc$gercek_tl) / sonuc$gercek_tl, 1)
print(sonuc, row.names = FALSE)
cat(sprintf("MAPE: %%%.1f\n", mean(abs(sonuc$hata_yuzde))))
