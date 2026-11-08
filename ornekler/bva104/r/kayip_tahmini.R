# BVA104 · Müşteri kaybı (churn) tahmini: lojistik regresyon (R, temel paketler)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva104/r/kayip_tahmini.R

df <- merge(read.csv("ornekler/veri/musteri_kayip.csv"),
            read.csv("ornekler/bva104/egitim_test_bolumu.csv"), by = "musteri_id")
df$premium <- as.integer(df$uyelik == "Premium")
df$kadin <- as.integer(df$cinsiyet == "K")
egitim <- subset(df, bolum == "egitim")
test <- subset(df, bolum == "test")

# 1) Lojistik regresyon (genelleştirilmiş doğrusal model, binom ailesi)
model <- glm(kayip ~ yas + kayit_suresi_gun + siparis_sayisi + toplam_harcama + ort_sepet +
               son_siparisten_gun + iade_orani + ort_kargo_gun + mobil_orani + premium + kadin,
             data = egitim, family = binomial)

# 2) Test kümesinde tahmin ve ölçütler
olasilik <- predict(model, newdata = test, type = "response")
tahmin <- as.integer(olasilik >= 0.5)
gercek <- test$kayip
DP <- sum(tahmin == 1 & gercek == 1); YP <- sum(tahmin == 1 & gercek == 0)
YN <- sum(tahmin == 0 & gercek == 1); DN <- sum(tahmin == 0 & gercek == 0)
kesinlik <- DP / (DP + YP); duyarlilik <- DP / (DP + YN)

# ROC AUC: rastgele seçilen bir kayıp müşterinin, kayıp olmayandan yüksek puan alma olasılığı
sira <- rank(olasilik)
n1 <- sum(gercek == 1); n0 <- sum(gercek == 0)
auc <- (sum(sira[gercek == 1]) - n1 * (n1 + 1) / 2) / (n1 * n0)

cat(sprintf("Doğruluk  : %.3f\nKesinlik  : %.3f\nDuyarlılık: %.3f\nF1        : %.3f\nROC AUC   : %.3f\n",
            mean(tahmin == gercek), kesinlik, duyarlilik,
            2 * kesinlik * duyarlilik / (kesinlik + duyarlilik), auc))
cat(sprintf("Karışıklık matrisi [[DN, YP], [YN, DP]]: [[%d, %d], [%d, %d]]\n", DN, YP, YN, DP))

# 3) Katsayılar: pozitif katsayı kayıp olasılığını artırır
print(round(summary(model)$coefficients[, c("Estimate", "Pr(>|z|)")], 4))
