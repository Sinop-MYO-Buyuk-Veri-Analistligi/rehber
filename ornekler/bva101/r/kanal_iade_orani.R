# BVA101 · Aynı problem üç dilde: satış kanalına göre iade oranı (R)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva101/r/kanal_iade_orani.R
# Yalnızca R'ın temel (base) yapıları kullanıldı; ek paket gerekmez.

DOSYA <- "ornekler/veri/siparisler.csv"
ESIK <- 0.10  # %10 ve üzeri iade oranı "dikkat" gerektirir

oran_hesapla <- function(pay, payda) {
  # Payda sıfırsa 0 döndürür; böylece sıfıra bölme olmaz
  if (payda == 0) return(0)
  pay / payda
}

# 1) Dosyayı oku ve her kanal için say
siparisler <- read.csv(DOSYA, encoding = "UTF-8")
sayac <- list()  # Örnek yapı: sayac[["Mobil"]] = c(siparis = 120, iade = 9)
for (i in seq_len(nrow(siparisler))) {
  kanal <- siparisler$kanal[i]
  if (is.null(sayac[[kanal]])) sayac[[kanal]] <- c(siparis = 0, iade = 0)
  sayac[[kanal]]["siparis"] <- sayac[[kanal]]["siparis"] + 1
  if (siparisler$iade[i] == 1) sayac[[kanal]]["iade"] <- sayac[[kanal]]["iade"] + 1
}

# 2) Sonuçları tablo biçiminde yazdır (format(), Türkçe harfleri doğru hizalar)
hucre <- function(x, genislik, sola = FALSE) format(x, width = genislik, justify = if (sola) "left" else "right")
cat(hucre("Kanal", 10, TRUE), hucre("Sipariş", 9), hucre("İade", 7), hucre("Oran", 8), "\n", sep = "")
for (kanal in sort(names(sayac))) {
  s <- sayac[[kanal]]
  oran <- oran_hesapla(s[["iade"]], s[["siparis"]])
  uyari <- if (oran >= ESIK) "  <- DİKKAT" else ""
  cat(hucre(kanal, 10, TRUE), hucre(s[["siparis"]], 9), hucre(s[["iade"]], 7),
      hucre(sprintf("%.1f%%", 100 * oran), 8), uyari, "\n", sep = "")
}
toplam_siparis <- sum(sapply(sayac, function(s) s[["siparis"]]))
toplam_iade <- sum(sapply(sayac, function(s) s[["iade"]]))
cat(hucre("TOPLAM", 10, TRUE), hucre(toplam_siparis, 9), hucre(toplam_iade, 7),
    hucre(sprintf("%.1f%%", 100 * oran_hesapla(toplam_iade, toplam_siparis)), 8), "\n", sep = "")

# Aynı sonucu R'ın vektör yeteneğiyle döngüsüz de alabilirsiniz:
# aggregate(iade ~ kanal, data = siparisler, FUN = function(x) round(100 * mean(x), 1))
