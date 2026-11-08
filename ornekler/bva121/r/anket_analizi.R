# BVA121 · Müşteri memnuniyeti anketi analizi (R, yalnızca temel paketler)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva121/r/anket_analizi.R

anket <- read.csv("ornekler/bva121/anket_yanitlari.csv", encoding = "UTF-8")
maddeler <- anket[, c("m1", "m2", "m3", "m4", "m5")]

# 1) Betimsel: frekans tabloları
print(table(anket$kanal))
print(table(anket$tavsiye))

# 2) Cronbach alfa: k/(k-1) * (1 - madde varyansları toplamı / toplam puan varyansı)
k <- ncol(maddeler)
alfa <- (k / (k - 1)) * (1 - sum(apply(maddeler, 2, var)) / var(rowSums(maddeler)))
cat(sprintf("\nCronbach alfa = %.3f (5 madde)\n", alfa))
# Not: psych paketi kuruluysa daha ayrıntılı çıktı için: psych::alpha(maddeler)

# 3) Ölçek puanı, kanala göre ortalama ve tek yönlü ANOVA
anket$memnuniyet <- rowMeans(maddeler)
print(aggregate(memnuniyet ~ kanal, data = anket, FUN = function(x) round(c(ort = mean(x), ss = sd(x), n = length(x)), 2)))
anova_modeli <- aov(memnuniyet ~ kanal, data = anket)
print(summary(anova_modeli))

# 4) Çapraz tablo ve ki-kare: kanal ile tavsiye etme ilişkili mi?
capraz <- table(anket$kanal, anket$tavsiye)
print(round(prop.table(capraz, margin = 1) * 100, 1))
print(chisq.test(capraz))
