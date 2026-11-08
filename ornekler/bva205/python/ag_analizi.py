"""BVA205 · Sosyal ağ analizi: merkezilik, köprü hesaplar ve topluluk tespiti (Python + NetworkX).

Veri: 80 sosyal medya hesabı arasındaki etkileşimler (yönsüz, ağırlıklı).
Çalıştırma (depo kök klasöründen):
    python ornekler/bva205/python/ag_analizi.py
Çıktı: docs/assets/gorseller/bva205_ag.png
"""

import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd

kenarlar = pd.read_csv("ornekler/veri/sosyal_ag_kenarlar.csv")
hesaplar = pd.read_csv("ornekler/veri/sosyal_ag_hesaplar.csv")

# %% 1) Ağı kur ve genel ölçüleri hesapla
G = nx.from_pandas_edgelist(kenarlar, "kaynak", "hedef", edge_attr="etkilesim_sayisi")
G.add_nodes_from(hesaplar["hesap"])  # hiç etkileşimi olmayan hesaplar da ağda yer alsın
print(f"Düğüm: {G.number_of_nodes()} · Kenar: {G.number_of_edges()} · Yoğunluk: {nx.density(G):.3f}")
print(f"Ortalama derece: {2 * G.number_of_edges() / G.number_of_nodes():.2f} · "
      f"Bağlı bileşen sayısı: {nx.number_connected_components(G)}")

# %% 2) Merkezilik: kim çok bağlantılı (derece), kim köprü (arasındalık)?
derece = pd.Series(dict(G.degree()), name="derece")
arasindalik = pd.Series(nx.betweenness_centrality(G, normalized=True), name="arasindalik")
tablo = pd.concat([derece, arasindalik], axis=1)
print("\nArasındalığı en yüksek 5 hesap (köprüler):")
print(tablo.sort_values("arasindalik", ascending=False).head(5).round(3).to_string())

# %% 3) Topluluk tespiti: açgözlü modülerlik (Clauset-Newman-Moore) — R/igraph ile aynı, belirlenimci algoritma
topluluklar = nx.community.greedy_modularity_communities(G)
modulerlik = nx.community.modularity(G, topluluklar)
etiket = {dugum: i for i, grup in enumerate(topluluklar) for dugum in grup}
hesaplar["bulunan"] = hesaplar["hesap"].map(etiket)
print(f"\nBulunan topluluk sayısı: {len(topluluklar)} · Modülerlik: {modulerlik:.3f}")
print(pd.crosstab(hesaplar["topluluk"], hesaplar["bulunan"]))

# %% 4) Görselleştirme: düğüm rengi = bulunan topluluk, boyutu = arasındalık
konum = nx.spring_layout(G, seed=7, k=0.35)
plt.figure(figsize=(8, 6), dpi=110)
nx.draw_networkx_edges(G, konum, alpha=0.25)
nx.draw_networkx_nodes(G, konum, node_color=[etiket[d] for d in G.nodes], cmap="tab10",
                       node_size=[60 + 3000 * arasindalik[d] for d in G.nodes])
kopruler = tablo.sort_values("arasindalik", ascending=False).head(3).index
nx.draw_networkx_labels(G, konum, labels={d: d for d in kopruler}, font_size=9)
plt.title("Karadeniz Ticaret sosyal ağı: topluluklar ve köprü hesaplar")
plt.axis("off")
plt.tight_layout()
plt.savefig("docs/assets/gorseller/bva205_ag.png")
