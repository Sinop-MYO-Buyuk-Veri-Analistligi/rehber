---
title: BVA105 Veri Yapıları ve Algoritmalar
description: Dizi, karma tablo, yığın, ağaç, graf ve Büyük-O; en çok satan ürünleri bulma problemi Python, Java ve C++ ile.
---

# BVA105 · Veri Yapıları ve Algoritmalar

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Zorunlu</span><span>5 AKTS</span><span>Python · Java · C++</span></div>

- Doğru veri yapısı aynı işi saniyelere indirir; Büyük-O bu farkı ölçer.
- **Uygulama:** en çok satan 5 ürünü Python, Java ve C++ ile bul.
- Dizi, karma tablo, ağaç ve grafın veri araçlarındaki karşılıkları.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ4, PÇ5, PÇ11, PÇ12 · ardından PÇ3, PÇ8, PÇ13, PÇ16</p>
</div>

## Ders neyi öğretir?

**Veri yapısı**, verinin bellekte nasıl düzenlendiğidir. **Algoritma** ise bir problemi çözen adımlar dizisidir. Doğru yapı ve algoritma seçimi, aynı işin 1 saniyede mi 1 saatte mi biteceğini belirler. Bu fark büyük veride daha da büyür.

??? info "Büyük-O gösterimi: "Veri 10 kat büyürse ne olur?""

    Büyük-O (*Big-O*), bir algoritmanın çalışma süresinin veri büyüdükçe nasıl arttığını gösterir:

    | Gösterim | Adı | 1.000 → 1.000.000 kayıt olunca iş | Örnek |
    |---|---|---|---|
    | O(1) | Sabit | Değişmez | Sözlükte anahtarla arama |
    | O(log n) | Logaritmik | ~2 katı | Sıralı dizide ikili arama |
    | O(n) | Doğrusal | 1.000 katı | Listeyi baştan sona tarama |
    | O(n log n) | Doğrusal-logaritmik | ~2.000 katı | Verimli sıralama (merge sort) |
    | O(n²) | Karesel | 1.000.000 katı | İç içe iki döngüyle her çifti karşılaştırma |

??? info "Temel veri yapıları ve veri dünyasındaki karşılıkları"

    | Yapı | Temel fikir | Veri işinde nerede karşınıza çıkar? |
    |---|---|---|
    | Dizi / liste (array) | Sıralı, indeksle erişim | NumPy dizileri, pandas sütunları |
    | Bağlı liste (linked list) | Her eleman bir sonrakini gösterir | Tampon bellekler, bazı kuyruk uygulamaları |
    | Yığıt (stack) — LIFO | Son giren ilk çıkar | Geri al (undo), fonksiyon çağrıları |
    | Kuyruk (queue) — FIFO | İlk giren ilk çıkar | Mesaj kuyrukları (Kafka, RabbitMQ), iş sıraları |
    | Karma tablo (hash table) | Anahtarı adrese çevirir, O(1) arama | Python `dict`, veritabanında hash join, gruplama |
    | Öncelik kuyruğu / yığın (heap) | En küçük (veya büyük) eleman hep tepede | En çok satan K ürün, zamanlayıcılar |
    | Ağaç (tree), B-ağacı | Hiyerarşik, sıralı arama | Veritabanı indeksleri |
    | Graf (graph) | Düğümler ve bağlantılar | Sosyal ağlar, rota planlama ([BVA205](../3-yariyil/bva205-sosyal-ag-analizi.md)) |

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Problem | Kullanılan yapı/algoritma |
    |---|---|---|
    | E-ticaret | Milyonlarca satış içinden en çok satan 100 ürün | Karma tablo + yığın (top-K) |
    | Bankacılık | Bir kart numarasının kara listede olup olmadığını anında sorgulama | Karma tablo, Bloom filtresi |
    | Lojistik | Depodan müşteriye en kısa rota | Graf + Dijkstra algoritması |
    | Sosyal medya | "Tanıyor olabileceğin kişiler" | Graf, genişlik öncelikli arama (BFS) |
    | Veritabanı | Milyonlarca satırda müşteri numarasıyla saniyenin altında arama | B-ağacı indeksi |
    | Yapay zekâ | Benzer belgeleri bulma (RAG sistemleri) | Vektör indeksleri (HNSW grafı) |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (11 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Zaman karmaşıklığı | Time complexity | Sürenin veri boyutuyla artışı |
    | Bellek karmaşıklığı | Space complexity | Bellek ihtiyacının artışı |
    | İkili arama | Binary search | Sıralı veride yarıya bölerek arama |
    | Sıralama | Sorting | Elemanları düzene koyma |
    | Karma fonksiyonu / çakışma | Hash function / collision | Anahtardan adres üretme / iki anahtarın aynı adrese düşmesi |
    | Yığın | Heap | Tepe elemanı her zaman en küçük/büyük olan ağaç |
    | Özyineleme | Recursion | Fonksiyonun kendini çağırması |
    | Böl ve yönet | Divide and conquer | Problemi parçalara bölüp çözme |
    | Açgözlü algoritma | Greedy algorithm | Her adımda o anki en iyi seçim |
    | Dinamik programlama | Dynamic programming | Alt problem sonuçlarını saklayıp yeniden kullanma |
    | Genişlik / derinlik öncelikli arama | BFS / DFS | Graf gezinme yöntemleri |

## Uygulama: aynı problem, üç dil

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva105_en_cok_satanlar.ipynb) Python örneğini tarayıcıda çalıştırın: [`en_cok_satanlar`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva105_en_cok_satanlar.ipynb)

!!! question "Problem"
    `siparis_kalemleri.csv` dosyasında 19.939 satır var. **En çok satan 5 ürünü** (toplam adete göre) bulun.

    Basit çözüm tüm ürünleri sıralamaktır: O(m log m). Burada daha verimli olan yolu kullanıyoruz:

    1. **Karma tablo** ile her ürünün toplam adedini tek geçişte sayın: O(n).
    2. **K boyutlu en küçük-yığın** (*min-heap*) tutun. Yığının tepesinde "listeye girmiş en zayıf ürün" durur. Yeni ürün ondan güçlüyse yer değiştirir: O(m log K).

=== "Python"

    ```python
    --8<-- "ornekler/bva105/python/en_cok_satanlar.py"
    ```

=== "Java"

    ```java
    --8<-- "ornekler/bva105/java/EnCokSatanlar.java"
    ```

=== "C++"

    ```cpp
    --8<-- "ornekler/bva105/cpp/en_cok_satanlar.cpp"
    ```

**Çıktı** (üç programda da aynı sıralama elde edildi):

```text
60 farklı ürün içinde en çok satan 5 ürün:
1. U106 Kablosuz Mouse             658 adet
2. U202 Organik Çay 500 g          657 adet
3. U205 Karadeniz Tereyağı 500 g   649 adet
4. U108 Web Kamerası               643 adet
5. U208 Kahve Çekirdeği 1 kg       641 adet
```

??? tip "Kendiniz deneyin"
    1. Ürünleri **ciroya** (`satir_tutari`) göre sıralayın. Liste değişiyor mu? Neden?
    2. `K = 5` yerine tüm ürünleri sıralayan sürümü yazın. 60 üründe fark hissedilmez; ama `uret_veri.py` ile 10 milyon satır üretip süreleri ölçün.
    3. Aynı sorunun SQL karşılığı: `SELECT urun_id, SUM(adet) FROM siparis_kalemleri GROUP BY urun_id ORDER BY 2 DESC LIMIT 5;`. Veritabanı da arka planda karma tablo ile gruplar ([BVA112](../2-yariyil/bva112-veritabani-teknolojileri.md)).

??? info "Neden bu üç dil?"

    - **Python:** Fikri en kısa yoldan ifade eder. Algoritmayı denemek ve veri işinde kullanmak için idealdir (`heapq`, `dict`).
    - **Java:** Stack Overflow 2025 anketinde geliştiricilerin %29,4'ü Java kullanıyor. Bankacılık ve kurumsal sistemlerde yaygındır. Büyük veri ekosisteminin önemli kısmı (Hadoop, Kafka, Spark'ın çalıştığı JVM) Java tabanlıdır.
    - **C++:** Kullanım oranı %23,5'tir ve performansın kritik olduğu yerlerde kullanılır. DuckDB, ClickHouse gibi hızlı veri motorlarının ve NumPy, TensorFlow gibi kütüphanelerin çekirdeği C/C++ ile yazılmıştır. Algoritma yarışmalarının ve teknik mülakatların da yaygın dilidir.

    | | Python | Java | C++ |
    |---|---|---|---|
    | Karma tablo | `dict` | `HashMap` | `unordered_map` |
    | Yığın (öncelik kuyruğu) | `heapq` (min) | `PriorityQueue` (min) | `priority_queue` (varsayılan max, `greater<>` ile min) |
    | Tip sistemi | Dinamik | Statik | Statik |
    | Bellek yönetimi | Otomatik | Otomatik (çöp toplayıcı) | Elle / RAII |
    | Hız | Yavaş (C kütüphaneleri hızlandırır) | Hızlı | En hızlı |

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Vektör arama yapıları:** Üretken yapay zekâ ile birlikte "anlamca benzer" belgeleri bulmak için kullanılan **HNSW** (hiyerarşik gezinilebilir küçük dünya grafı) gibi yapılar vektör veritabanlarının temeli oldu (Malkov ve Yashunin, 2020).
    - **Olasılıksal veri yapıları:** Milyarlarca kayıtta "yaklaşık" ama çok hızlı yanıt veren *sketch* yapıları (HyperLogLog, Count-Min, Bloom filtresi) bulut veri ambarlarının `APPROX_COUNT_DISTINCT` gibi fonksiyonlarının arkasındadır (Cormode, 2017).
    - **Sütunlu ve vektörize işleme:** DuckDB, Polars ve Apache Arrow veriyi satır satır değil, sütun blokları hâlinde işleyerek işlemci önbelleğini verimli kullanıyor.
    - **Mülakatların değişimi:** Yapay zekâ kod asistanları yaygınlaştıkça şirketler ezber algoritma sorularından çok, **karmaşıklığı açıklama**, kod okuma ve hata ayıklama becerisini ölçmeye yöneliyor.

## Kariyer araçları

### Kopya kağıdı

| Durum | Doğru yapı | Neden? |
|---|---|---|
| "Bu kayıt var mı?" sorusu çok soruluyor | Küme / karma tablo | O(1) arama |
| En büyük/küçük K eleman | Yığın | O(n log K) |
| Sıralı veride arama | İkili arama | O(log n) |
| İlk gelen ilk işlenir | Kuyruk | FIFO |
| Geri alma, parantez kontrolü | Yığıt | LIFO |
| İlişki ağları, rota | Graf | BFS/DFS, Dijkstra |
| Aralık sorguları (tarih aralığı) | Sıralı yapı / B-ağacı | Sıralı tarama |

??? question "Mülakat soruları"

    ??? question "Bir listede bir elemanı aramak ile bir sözlükte (dict) aramak arasındaki fark nedir?"
        Listede arama, elemanları tek tek kontrol eder: O(n). Sözlük ise anahtarı karma fonksiyonuyla doğrudan adrese çevirir: ortalama O(1). 1 milyon müşteri numarası içinde 10.000 sorgu yapılıyorsa liste ile 10 milyar karşılaştırma gerekebilir. Sözlükle bu yaklaşık 10.000 işleme iner.

    ??? question "Karma tablolarda çakışma (collision) nedir, nasıl çözülür?"
        İki farklı anahtar aynı adrese düştüğünde çakışma olur. Ayrık zincirleme (aynı adreste küçük bir liste tutmak) veya açık adresleme (bir sonraki boş yeri aramak) ile çözülür. İyi bir karma fonksiyonu ve yeterli doluluk oranı, ortalama O(1) performansı korur.

    ??? question "İkili arama neden sıralı veri ister?"
        İkili arama her adımda ortadaki elemana bakar ve aranan değerin sağda mı solda mı olduğuna karar verir. Bu karar ancak veri sıralıysa doğrudur. Sıralama maliyeti O(n log n) olduğundan, tek bir arama için sıralamak verimsizdir. Çok sayıda arama yapılacaksa önce sıralamak (veya indeks oluşturmak) kârlıdır.

    ??? question "Veritabanında indeks neden sorguyu hızlandırır, ama eklemeyi yavaşlatır?"
        İndeks (genellikle B-ağacı) sütun değerlerini sıralı tutar ve aramayı O(log n)'e indirir. Ancak her yeni kayıtta indeksin de güncellenmesi gerekir. Bu yüzden çok sık yazılan tablolarda gereksiz indeks performansı düşürür.

??? note "Ücretsiz pratik platformları"

    - **LeetCode**, **HackerRank** ve **NeetCode**: mülakat tarzı problemler. HackerRank'in SQL ve Python sertifika testleri ücretsizdir.
    - **VisuAlgo** (<https://visualgo.net>): Veri yapılarını ve algoritmaları adım adım animasyonla gösterir.

??? note "Portfolyo projesi önerisi"

    > **"Algoritma Hız Karşılaştırması":** 10 bin, 100 bin ve 1 milyon satırlık sipariş verisinde "en çok satan K ürün" problemini üç yöntemle çözün: tam sıralama, yığın ve pandas `nlargest`. Süreleri grafikle gösterin ve sonucu Büyük-O ile açıklayın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (11)"

    **Akademik ve ders kitapları**

    - Cormen, T. H., Leiserson, C. E., Rivest, R. L. ve Stein, C. (2022). *Introduction to Algorithms* (4. baskı). MIT Press.
    - Skiena, S. S. (2020). *The Algorithm Design Manual* (3. baskı). Springer.
    - Erickson, J. (2019). *Algorithms*. Ücretsiz: <https://jeffe.cs.illinois.edu/teaching/algorithms/>
    - Cormode, G. (2017). Data Sketching. *Communications of the ACM, 60*(9), 48–55. <https://doi.org/10.1145/3080008>
    - Malkov, Y. A. ve Yashunin, D. A. (2020). Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs. *IEEE TPAMI, 42*(4), 824–836. <https://doi.org/10.1109/TPAMI.2018.2889473>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - Python. *heapq — Heap queue algorithm*. <https://docs.python.org/3/library/heapq.html>
    - Oracle. *Java PriorityQueue*. <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/PriorityQueue.html>
    - cppreference. *std::priority_queue*. <https://en.cppreference.com/w/cpp/container/priority_queue>
    - Stack Overflow (2025). *Developer Survey 2025 — Technology*. <https://survey.stackoverflow.co/2025/technology/>

    **Uygulayıcı deneyimi**

    - Bhargava, A. Y. (2024). *Grokking Algorithms* (2. baskı). Manning.
    - Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. (3. bölüm: indeksler, B-ağaçları ve LSM ağaçları)
