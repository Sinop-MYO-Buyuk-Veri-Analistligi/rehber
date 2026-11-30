---
title: BVA205 Sosyal Ağ Analizi
description: Graf kavramları, merkezilik ölçüleri, köprüler ve topluluk tespiti; aynı ağ analizi Python (NetworkX), R (igraph) ve Gephi ile.
---

# BVA205 · Sosyal Ağ Analizi

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Zorunlu</span><span>4 AKTS</span><span>Python (NetworkX) · R (igraph) · Gephi</span></div>

- İlişkileri ağ olarak modelle: kim etkili, kim köprü, hangi topluluklar var?
- **Uygulama:** 80 hesaplık marka ağı NetworkX, igraph ve Gephi ile.
- Merkezilik ölçüleri ve topluluk tespiti.

<p class="pc">Program çıktılarına katkı: PÇ1 · ardından PÇ3, PÇ4, PÇ8, PÇ12, PÇ14, PÇ16</p>
</div>

## Ders neyi öğretir?

**Sosyal ağ analizi** (SNA), aktörleri (kişi, hesap, kurum) **düğüm**, aralarındaki ilişkileri **kenar** olarak ele alıp yapıyı inceler. Burada önemli olan aktörlerin tek başına ne yaptığından çok, **ağdaki konumlarıdır**.

??? info "Temel kavramlar"

    - **Yönlü / yönsüz ağ:** Takip etme yönlüdür (A, B'yi takip eder). Arkadaşlık yönsüzdür.
    - **Ağırlıklı ağ:** Kenarın bir şiddeti vardır (etkileşim sayısı, para transferi tutarı).
    - **Yoğunluk:** Olası tüm bağlantıların yüzde kaçı gerçekleşmiş?
    - **Bağlı bileşen:** Birbirine yol ile ulaşabilen düğüm grubu.

??? info "Merkezilik ölçüleri: "önemli" kimdir?"

    | Ölçü | Soru | İş dünyasındaki anlamı |
    |---|---|---|
    | **Derece** (degree) | Kaç bağlantısı var? | Popülerlik, doğrudan erişim |
    | **Arasındalık** (betweenness) | Başkaları arasındaki en kısa yolların ne kadarı onun üzerinden geçiyor? | **Köprü** rolü, bilgi akışını kontrol |
    | **Yakınlık** (closeness) | Herkese ortalama ne kadar yakın? | Bilgiyi hızlı yayma |
    | **Özvektör / PageRank** | Önemli düğümlerle mi bağlantılı? | Nüfuz, prestij |

??? info "Topluluk tespiti"

    Ağda **içeride sık, dışarıyla seyrek bağlantılı** grupları bulmaktır. **Modülerlik** (*modularity*) ölçüsü bölümlemenin kalitesini gösterir. 0,3'ün üzerindeki değerler belirgin topluluk yapısına işaret eder. Yaygın algoritmalar açgözlü modülerlik (Clauset-Newman-Moore), Louvain ve onun geliştirilmiş hâli olan Leiden'dir (Traag, Waltman ve van Eck, 2019).

## Sektörde nerede kullanılır?

??? example "Sektörlerden 7 örnek"

    | Sektör | Uygulama | Ağ ölçüsü |
    |---|---|---|
    | Pazarlama | Etkileyici (influencer) seçimi, ağızdan ağıza yayılım | Derece, özvektör, arasındalık |
    | Bankacılık | Kara para aklama ve dolandırıcılık halkalarının tespiti | Topluluk, döngüler |
    | Telekom | Abone kaybının ağ içinde yayılması ("arkadaşı ayrılan ayrılır") | Komşuluk etkisi |
    | Siber güvenlik | Bot ağları ve koordineli kampanyalar | Topluluk, benzerlik |
    | İnsan kaynakları | Kurum içi iletişim ağı, kilit çalışanlar | Arasındalık |
    | Lojistik | Tedarik zinciri kırılganlığı | Arasındalık, bileşenler |
    | Sağlık | Salgın yayılımının modellenmesi | Ağ yapısı, merkezilik |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Graf / ağ | Graph / network | Düğüm ve kenarlardan oluşan yapı |
    | Düğüm / kenar | Node (vertex) / edge (link) | Aktör / ilişki |
    | Komşuluk matrisi | Adjacency matrix | Kimin kime bağlı olduğunu gösteren tablo |
    | Kenar listesi | Edge list | Her satırı bir ilişki olan tablo |
    | Yoğunluk | Density | Gerçekleşen / olası bağlantı oranı |
    | En kısa yol | Shortest path | İki düğüm arasındaki en az adımlı yol |
    | Derece / arasındalık / yakınlık merkeziliği | Degree / betweenness / closeness centrality | Önem ölçüleri |
    | Topluluk | Community / cluster | Yoğun bağlantılı alt grup |
    | Modülerlik | Modularity | Topluluk bölümlemesinin kalitesi |
    | Homofili | Homophily | Benzerlerin birbirine bağlanma eğilimi |
    | Yapısal boşluk | Structural hole | İki grup arasındaki bağlantısızlık; köprüye fırsat |
    | Kuvvete yönelme yerleşimi | Force-directed layout | Ağı çizmek için fizik benzetimli yerleşim |

## Uygulama: aynı ağ, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva205_ag_analizi.ipynb) Python örneğini tarayıcıda çalıştırın: [`ag_analizi`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva205_ag_analizi.ipynb)

!!! question "Problem"
    Karadeniz Ticaret'in pazarlama ekibi, marka hakkında konuşan **80 sosyal medya hesabı** arasındaki etkileşimleri topladı (`sosyal_ag_kenarlar.csv`: 202 bağlantı ve etkileşim sayısı; `sosyal_ag_hesaplar.csv`: hesabın ilgi alanı ve takipçi sayısı). Ekip şunları soruyor:

    1. Ağ ne kadar yoğun? Kopuk hesap var mı?
    2. Farklı ilgi gruplarını birbirine bağlayan **köprü hesaplar** hangileri? Kampanya için en uygun elçiler bunlar olabilir.
    3. Veriden kendiliğinden ortaya çıkan topluluklar, hesapların bilinen ilgi alanlarıyla örtüşüyor mu?

=== "Python (NetworkX)"

    ```python
    --8<-- "ornekler/bva205/python/ag_analizi.py"
    ```

=== "R (igraph)"

    ```r
    --8<-- "ornekler/bva205/r/ag_analizi.R"
    ```

=== "Gephi"

    **Gephi**, ağları görsel olarak keşfetmek için kullanılan ücretsiz ve açık kaynaklı bir masaüstü programıdır. İndirme: <https://gephi.org>

    1. **Dosya > İçe aktar > Elektronik tablo**: Önce `sosyal_ag_hesaplar.csv` dosyasını *Düğüm tablosu* olarak alın (`hesap` sütununu *Id* olarak eşleyin). Sonra `sosyal_ag_kenarlar.csv` dosyasını *Kenar tablosu* olarak alın (`kaynak` → *Source*, `hedef` → *Target*, `etkilesim_sayisi` → *Weight*). Ağ türü: **Yönsüz**. İkisini aynı çalışma alanına ekleyin.
    2. **İstatistikler** panelinde sırayla çalıştırın: *Ortalama Derece*, *Ağ Yoğunluğu*, *Ağ Çapı* (arasındalık ve yakınlık merkeziliğini hesaplar) ve *Modülerlik*.
    3. **Görünüm** panelinde düğümleri *Modularity Class* niteliğine göre renklendirin. Boyutlarını *Betweenness Centrality* ile ölçekleyin.
    4. **Yerleşim** panelinde **ForceAtlas 2** algoritmasını çalıştırın. Topluluklar ayrışınca durdurun ve *Etiketleri göster* seçeneğini açın.
    5. **Veri Laboratuvarı**'nda düğüm tablosunu *Betweenness Centrality* sütununa göre sıralayıp köprü hesapları bulun. Sonucu CSV olarak dışa aktarın.
    6. **Önizleme** sekmesinden yüksek çözünürlüklü PNG veya SVG çıktısı alın.

    Not: Gephi'nin modülerlik aracı Louvain yöntemini kullanır ve rastgelelik içerir. Bu yüzden topluluk numaraları ve sayısı Python/R sonucundan biraz farklı çıkabilir. Merkezilik değerleri ise aynıdır.

**Sonuçlar** (Python ve R birebir aynı değerleri verdi)

- **80 düğüm, 202 kenar, yoğunluk 0,064**, ortalama derece 5,05. Bir hesap (@spor_12) hiç etkileşime girmemiş, bu yüzden ağda 2 bağlı bileşen var.
- **Köprü hesaplar** (normalleştirilmiş arasındalık):

| Hesap | Derece | Arasındalık |
|---|---:|---:|
| @gast_15 | 10 | 0,110 |
| @kita_02 | 9 | 0,109 |
| @kita_19 | 9 | 0,094 |
| @tekn_01 | 10 | 0,092 |
| @spor_01 | 7 | 0,088 |

- **Topluluk tespiti** (açgözlü modülerlik): 5 topluluk, **modülerlik 0,585**. Bulunan dört ana topluluk, hesapların gerçek ilgi alanlarıyla neredeyse birebir örtüşüyor (80 hesabın 76'sı doğru grupta). Beşinci "topluluk" etkileşimsiz tek hesaptır.

![NetworkX ile çizilen ağ: renkler toplulukları, düğüm boyutu arasındalığı gösteriyor](../../assets/gorseller/bva205_ag.png)

!!! success "Pazarlama ekibine öneri"
    Kampanyayı en çok takipçili hesaplarla değil, **farklı toplulukları birbirine bağlayan köprü hesaplarla** (ör. @gast_15, @kita_02, @tekn_01) başlatmak, mesajın tek bir ilgi grubunda kalmayıp ağın geneline yayılmasını sağlayabilir. Etkiyi ölçmek için köprü hesaplarla ve yalnızca popüler hesaplarla yapılan iki kampanyayı A/B testiyle karşılaştırın.

??? tip "Kendiniz deneyin"
    1. Louvain ve Leiden algoritmalarını deneyin (`nx.community.louvain_communities`, igraph `cluster_leiden`). Topluluk sayısı ve modülerlik nasıl değişiyor? Neden her çalıştırmada farklı olabilir?
    2. PageRank merkeziliğini hesaplayıp derece ile karşılaştırın.
    3. Köprü hesapları ağdan çıkarın (`G.remove_nodes_from(...)`). Bağlı bileşen sayısı nasıl değişiyor? Bu, ağın kırılganlığını gösterir.

??? info "Neden bu üç araç?"

    - **NetworkX (Python):** Ağ analizinin Python'daki standart kütüphanesi. Veri işleme ve makine öğrenmesi akışlarıyla kolayca birleşir.
    - **igraph (R ve Python):** C ile yazılmış çekirdeği sayesinde büyük ağlarda hızlıdır. Sosyal bilim araştırmalarında yaygındır.
    - **Gephi:** Kod gerektirmeyen, etkileşimli ağ görselleştirme aracı. Gazetecilik, dijital medya araştırması ve sunum hazırlamada sık kullanılır.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Graf veritabanları ve bilgi grafları:** Neo4j gibi graf veritabanları ve kurumsal bilgi grafları, dolandırıcılık tespiti ve öneri sistemlerinde yaygınlaşıyor. Büyük dil modelleriyle birleştirilen **GraphRAG** yaklaşımı, belgelerdeki varlık ilişkilerini kullanarak daha tutarlı yanıt üretmeyi hedefliyor.
    - **Graf sinir ağları (GNN):** Ağ yapısını doğrudan öğrenen modeller ilaç keşfi, öneri ve dolandırıcılık tespitinde kullanılıyor.
    - **Veri erişimi sorunu:** Büyük sosyal medya platformlarının API'lerini ücretli hâle getirmesi veya kısıtlaması akademik ve sektörel sosyal medya analizini zorlaştırdı. AB Dijital Hizmetler Yasası araştırmacılara veri erişimi için yeni bir çerçeve getirdi.
    - **Bot ve koordineli davranış tespiti:** Sahte hesap ağlarını bulmak, seçimler ve kriz dönemlerinde giderek daha önemli hâle geliyor (Ferrara ve diğ., 2016). Ayrıca bkz. [BVA119 Medya Okuryazarlığı](../1-yariyil/bva119-medya-okuryazarligi.md).

## Kariyer araçları

### Kopya kağıdı: NetworkX ↔ igraph

| İşlem | NetworkX | igraph (R) |
|---|---|---|
| Ağ oluştur | `nx.from_pandas_edgelist(df, "a", "b")` | `graph_from_data_frame(df, directed = FALSE)` |
| Düğüm / kenar sayısı | `G.number_of_nodes()` / `G.number_of_edges()` | `vcount(G)` / `ecount(G)` |
| Derece | `dict(G.degree())` | `degree(G)` |
| Arasındalık | `nx.betweenness_centrality(G)` | `betweenness(G, normalized = TRUE)` |
| PageRank | `nx.pagerank(G)` | `page_rank(G)$vector` |
| En kısa yol | `nx.shortest_path(G, a, b)` | `shortest_paths(G, a, b)` |
| Topluluk | `nx.community.louvain_communities(G)` | `cluster_louvain(G)` |
| Gephi'ye aktar | `nx.write_gexf(G, "ag.gexf")` | `write_graph(G, "ag.graphml", "graphml")` |

??? question "Mülakat soruları"

    ??? question "Derece merkeziliği yüksek bir hesap neden her zaman en etkili hesap değildir?"
        Çok bağlantısı olan bir hesap, tek bir topluluğun içinde kapalı kalmış olabilir. Arasındalığı yüksek bir hesap ise farklı grupları bağlar ve bilginin bir gruptan diğerine geçmesini sağlar. Hedef, mesajın farklı kitlelere yayılmasıysa köprü konumundaki hesaplar daha değerlidir.

    ??? question "Topluluk tespit algoritması iki farklı çalıştırmada farklı sonuç verdi. Neden?"
        Louvain gibi algoritmalar rastgele bir sırayla düğümleri işler ve yerel en iyi çözümlerde takılabilir. Bu yüzden sonuçlar değişebilir. Tohum (seed) sabitlenir, birden çok çalıştırma yapılıp en yüksek modülerlik seçilir veya daha kararlı Leiden algoritması kullanılır. Sonuçlar iş bilgisiyle doğrulanmalıdır.

    ??? question "Bir bankada dolandırıcılık tespitinde ağ analizini nasıl kullanırsınız?"
        Hesapları düğüm, para transferlerini kenar olarak modellerim. Kısa sürede çok sayıda hesap arasında dönen para döngülerini, yeni açılmış hesaplardan oluşan yoğun toplulukları ve ortak cihaz/IP kullanan hesap gruplarını ararım. Ağ özelliklerini (derece, topluluk büyüklüğü) makine öğrenmesi modeline girdi olarak eklerim.

??? note "Ücretsiz eğitim"

    - Barabási, A.-L. *Network Science* (ücretsiz etkileşimli kitap).
    - **NetworkX** ve **igraph** öğreticileri.
    - **Gephi** "Quick Start" kılavuzu ve topluluk eğitimleri.

??? note "Portfolyo projesi önerisi"

    > **"GitHub İş Birliği Ağı":** Açık kaynaklı bir veri bilimi projesinin (ör. pandas) katkıcılarını GitHub API'siyle toplayın. Aynı dosyayı değiştiren katkıcılar arasında kenar kurun, toplulukları ve köprü katkıcıları bulun, Gephi ile görselleştirin. Bulguları bir blog yazısıyla anlatın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (9)"

    **Akademik ve ders kitapları**

    - Barabási, A.-L. (2016). *Network Science*. Cambridge University Press. Ücretsiz: <https://networksciencebook.com/>
    - Newman, M. (2018). *Networks* (2. baskı). Oxford University Press.
    - Traag, V. A., Waltman, L. ve van Eck, N. J. (2019). From Louvain to Leiden: guaranteeing well-connected communities. *Scientific Reports, 9*, 5233. <https://doi.org/10.1038/s41598-019-41695-z>
    - Ferrara, E., Varol, O., Davis, C., Menczer, F. ve Flammini, A. (2016). The Rise of Social Bots. *Communications of the ACM, 59*(7), 96–104. <https://doi.org/10.1145/2818717>
    - Menczer, F., Fortunato, S. ve Davis, C. A. (2020). *A First Course in Network Science*. Cambridge University Press.

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - NetworkX. *Algorithms — Centrality, Community*. <https://networkx.org/documentation/stable/reference/algorithms/>
    - igraph. *R igraph manual*. <https://r.igraph.org/>
    - Gephi. *Quick Start Guide*. <https://gephi.org/users/quick-start/>

    **Uygulayıcı deneyimi**

    - Microsoft Research (2024). *GraphRAG: Unlocking LLM discovery on narrative private data*. <https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/>
