# BVA205 · Sosyal ağ analizi: merkezilik, köprü hesaplar ve topluluk tespiti (R + igraph)
# Çalıştırma (depo kök klasöründen):  Rscript ornekler/bva205/r/ag_analizi.R

suppressPackageStartupMessages(library(igraph))

kenarlar <- read.csv("ornekler/veri/sosyal_ag_kenarlar.csv")
hesaplar <- read.csv("ornekler/veri/sosyal_ag_hesaplar.csv")

# 1) Ağı kur (yönsüz) ve genel ölçüler
G <- graph_from_data_frame(kenarlar, directed = FALSE, vertices = hesaplar)
cat(sprintf("Düğüm: %d · Kenar: %d · Yoğunluk: %.3f\n", vcount(G), ecount(G), edge_density(G)))
cat(sprintf("Ortalama derece: %.2f · Bağlı bileşen sayısı: %d\n", mean(degree(G)), components(G)$no))

# 2) Merkezilik
tablo <- data.frame(hesap = V(G)$name, derece = degree(G),
                    arasindalik = round(betweenness(G, directed = FALSE, normalized = TRUE, weights = NA), 3))
cat("\nArasındalığı en yüksek 5 hesap (köprüler):\n")
print(head(tablo[order(-tablo$arasindalik), ], 5), row.names = FALSE)

# 3) Topluluk tespiti: açgözlü modülerlik (Clauset-Newman-Moore) — NetworkX ile aynı algoritma
topluluk <- cluster_fast_greedy(G, weights = NA)
cat(sprintf("\nBulunan topluluk sayısı: %d · Modülerlik: %.3f\n", length(topluluk), modularity(topluluk)))
print(table(gercek = V(G)$topluluk, bulunan = membership(topluluk)))
