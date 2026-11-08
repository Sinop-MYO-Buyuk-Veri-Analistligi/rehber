# BVA201 · Uçtan uca vaka: 2025 kârlılığı hangi kategori ve kanalda eriyor? (R + dplyr)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva201/r/karlilik_analizi.R
# Varsayımlar Python sürümündekiyle aynıdır.

suppressPackageStartupMessages(library(dplyr))

kalem <- read.csv("ornekler/veri/siparis_kalemleri.csv")
siparis <- read.csv("ornekler/veri/siparisler.csv")
urun <- read.csv("ornekler/veri/urunler.csv")

df <- kalem |>
  inner_join(siparis, by = "siparis_id") |>
  inner_join(select(urun, urun_id, kategori, birim_maliyet_orani), by = "urun_id") |>
  filter(substr(siparis_tarihi, 1, 4) == "2025") |>
  mutate(brut_ciro = adet * birim_fiyat,
         indirim_tl = brut_ciro - satir_tutari,
         net_ciro = if_else(iade == 0, satir_tutari, 0),
         maliyet = if_else(iade == 0, brut_ciro * birim_maliyet_orani, 0),
         brut_kar = net_ciro - maliyet)

cat(sprintf("2025 toplam: net ciro %s TL · brüt kâr %s TL · marj %%%.1f\n\n",
            format(round(sum(df$net_ciro)), big.mark = ","), format(round(sum(df$brut_kar)), big.mark = ","),
            100 * sum(df$brut_kar) / sum(df$net_ciro)))

ozet <- df |>
  group_by(kategori, kanal) |>
  summarise(net_ciro = sum(net_ciro), brut_kar = sum(brut_kar),
            marj_yuzde = 100 * sum(brut_kar) / sum(net_ciro),
            indirim_payi_yuzde = 100 * sum(indirim_tl) / sum(brut_ciro),
            iade_orani_yuzde = 100 * mean(iade), .groups = "drop") |>
  arrange(marj_yuzde)

cat("Marjı en DÜŞÜK 5 kategori-kanal kombinasyonu:\n")
print(as.data.frame(mutate(head(ozet, 5), across(where(is.numeric), \(x) round(x, 1)))))
