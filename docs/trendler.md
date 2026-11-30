---
title: Trendler 2026
description: Anket ve raporlarla 2026'da veri alanını şekillendiren eğilimler; yapay zekâ ve ajanlar, Python ve SQL, lakehouse ve tek makinede büyük veri, bulut, iş zekâsı, düzenlemeler, beceriler ve Türkiye.
---

# Trendler 2026

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Kasım 2026</span><span>9 eğilim</span><span>Anket ve raporlara dayalı</span></div>

- Yapay zekâ her işin parçası oldu; analistin farkı doğru soruyu sormak ve sonucu doğrulamak.
- Python ve SQL veri alanının ortak dili; lakehouse, tek makinede analitik ve bulut yaygınlaşıyor.
- Her eğilimde rehberde nereden başlayacağınız gösterilir; rakamlar Kasım 2026 itibarıyla yayımlanmış kaynaklardan.
</div>

<div class="rakamlar">
<div><b>%88</b><span>kuruluş yapay zekâ kullanıyor</span><small>Stanford AI Index 2026</small></div>
<div><b>%55,8</b><span>Copilot'la görev daha hızlı bitti</span><small>Peng ve diğ., 2023</small></div>
<div><b>%58,6</b><span>geliştirici SQL kullanıyor</span><small>Stack Overflow 2025</small></div>
<div><b>945 TWh</b><span>veri merkezlerinin 2030 tüketimi (beklenti)</span><small>IEA, 2025</small></div>
</div>

## Dokuz eğilim

??? info "1. Yapay zekâ her işin parçası oldu"

    | Gösterge | Değer | Kaynak |
    |---|---|---|
    | Yapay zekâ kullanan kuruluşların oranı | **%88** | Stanford AI Index 2026 |
    | Üretken yapay zekânın nüfus içinde ulaştığı oran (ilk 3 yılda) | **%53** | Stanford AI Index 2026 |
    | Kamuya bildirilen yapay zekâ olayları | **233 → 362** (bir yılda) | Stanford AI Index 2026 |
    | Türkiye'de üretken yapay zekâ kullanan bireyler (16–74 yaş) | **%19,2** | TÜİK, 2025 |
    | Türkiye'de yapay zekâ kullanan girişimler (10+ çalışan) | **%7,5** (2021: %2,7) | TÜİK, 2025 |

    Analist açısından en büyük değişiklik, kod ve sorgu yazmanın **yapay zekâ asistanlarıyla** hızlanmasıdır. GitHub Copilot üzerine yapılan kontrollü bir deneyde araç kullanan geliştiriciler görevi ortalama **%55,8 daha hızlı** tamamladı (Peng ve diğ., 2023). Excel'deki `=COPILOT()` işlevi, Power BI'daki Copilot ve Tableau'daki ajan özellikleri doğal dille analiz yapmayı sağlıyor.

    **Yapay zekâ ajanları** (*agentic AI*): Bir hedef verildiğinde adımları kendisi planlayan, araç kullanan (sorgu çalıştırma, dosya okuma, kod yürütme) ve sonucu raporlayan sistemler 2025–2026'da hızla yaygınlaştı. Sertifika programları da bunu izliyor: Microsoft yeni **AB-** serisi sınavlarını, Google Cloud ise *Agentic Architect* sertifikasını duyurdu.

    !!! tip "Rehberde nereden başlamalı?"
        [BVA118 Üretken Yapay Zekâlar](dersler/2-yariyil/bva118-uretken-yapay-zekalar.md) (istem, JSON çıktı, RAG) · [BVA110 Doğal Dil İşleme](dersler/2-yariyil/bva110-dogal-dil-isleme.md) · [Yapay zekâ etiği](hukuk-ve-etik/yapay-zeka-yasasi-ve-etik.md)

??? info "2. Hangi asistan, ne kadar kullanılıyor?"

    Similarweb verilerine göre Mayıs 2026'da üretken yapay zekâ sohbet sitelerinin web trafiği payları:

    | Asistan | Trafik payı |
    |---|--:|
    | ChatGPT | %52,7 |
    | Gemini | %27,3 |
    | Claude | %8,9 |
    | DeepSeek | %4,0 |
    | Grok | %2,8 |
    | Microsoft Copilot | %2,0 |
    | Perplexity | %1,3 |

    Stack Overflow 2025 anketinde geliştiricilerin en çok kullandığı modeller OpenAI GPT (%81,4), Claude Sonnet (%42,8) ve Gemini Flash (%35,3) oldu. Pazar hızla değiştiği için **tek bir araca bağlanmamak** ve aynı görevi farklı asistanlarla karşılaştırabilmek önemlidir ([BVA118](dersler/2-yariyil/bva118-uretken-yapay-zekalar.md)'deki üç asistan uygulaması bunun için tasarlandı).

??? info "3. Python ve SQL: veri alanının ortak dili"

    Stack Overflow 2025 Geliştirici Anketi'nde en çok kullanılan diller **JavaScript (%66)**, **SQL (%58,6)** ve **Python (%57,9)** oldu. GitHub'ın *Octoverse 2025* raporuna göre yapay zekâ ile yazılan kodun artması, tip güvenliği olan dillere ilgiyi artırdı ve **TypeScript** GitHub'da en çok kullanılan dil oldu. Veri analistliği için ise **SQL + Python** ikilisi açık ara en değerli temeldir.

    | Veritabanı (Stack Overflow 2025) | Kullanım |
    |---|--:|
    | PostgreSQL | %55,6 |
    | MySQL | %40,5 |
    | SQLite | %37,5 |
    | Microsoft SQL Server | %30,1 |
    | Oracle | %10,6 |

    !!! tip "Rehberde nereden başlamalı?"
        [BVA101](dersler/1-yariyil/bva101-programlama-temelleri.md) · [BVA112](dersler/2-yariyil/bva112-veritabani-teknolojileri.md) · [Mülakat SQL soruları](kariyer/mulakat.md)

??? info "4. Lakehouse ve “tek makinede büyük veri”"

    - **Lakehouse mimarisi:** Veri gölünün esnekliği ile veri ambarının güvenilirliğini birleştiren yaklaşım (Databricks, Microsoft Fabric, Snowflake). **Apache Iceberg** ve **Delta Lake** gibi açık tablo biçimleri, aynı veriyi farklı motorlarla sorgulamayı kolaylaştırıyor.
    - **Tek makinede analitik:** Bilgisayarların güçlenmesiyle **DuckDB** ve **Polars** gibi araçlar, eskiden küme gerektiren milyonlarca satırlık veriyi dizüstü bilgisayarda saniyeler içinde işliyor. [BVA106](dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md)'daki 5 milyon satırlık örnek bunu Spark ve Hive ile karşılaştırıyor.
    - **Ücretsiz öğrenme ortamları:** Databricks, Haziran 2025'te ücretsiz **Free Edition**'ı duyurdu. Bulut sağlayıcıların ücretsiz katmanları da öğrenmeyi kolaylaştırıyor ([BVA203](dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md)).

??? info "5. Bulut: üç büyükler"

    Synergy Research verilerine göre AWS, Microsoft ve Google, 2025'in üçüncü çeyreğinde bulut altyapı pazarının yaklaşık **üçte ikisini** elinde tutuyordu. Stack Overflow 2025 anketinde geliştiricilerin kullandığı bulut platformları: **AWS %43,3**, **Azure %26,3**, **Google Cloud %24,6**. Bu nedenle [BVA203](dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md)'te aynı uygulama üç bulutta da gösterilir.

??? info "6. İş zekâsında yapay zekâ ve “anlamsal katman”"

    - Gartner'ın 2026 Analitik ve İş Zekâsı Platformları değerlendirmesinde Tableau **14. kez** Liderler arasında yer aldı. Power BI ise Microsoft 365 ekosistemiyle kurumsal pazarda en yaygın araçlardan biri olmayı sürdürüyor.
    - Panolar artık doğal dille soru sorulabilen ortamlara dönüşüyor. Bu da **tanımları tek yerde tutan anlamsal katmanı** (*semantic layer*: ölçüler, KPI tanımları) daha önemli hâle getiriyor. "Ciro" her raporda aynı şekilde hesaplanmalıdır ([BVA209](dersler/3-yariyil/bva209-veri-gorsellestirme.md)).

??? info "7. Düzenlemeler sıkılaşıyor"

    - **AB Yapay Zekâ Yasası:** Şeffaflık yükümlülükleri 2 Ağustos 2026'da başladı. Dijital Omnibus ile Ek III yüksek riskli sistemlerin tarihi **2 Aralık 2027**'ye ertelendi ([ayrıntılar](hukuk-ve-etik/yapay-zeka-yasasi-ve-etik.md)).
    - **Türkiye:** *Yapay Zekâ Eylem Planı (2026–2030)* Ağustos 2026'da yürürlüğe girdi. KVKK, 2025'te üretken yapay zekâ rehberini yayımladı. 2026 idari para cezaları %25,49 artırıldı ([KVKK](hukuk-ve-etik/kvkk.md)).

??? info "8. Sürdürülebilirlik: yapay zekânın enerji maliyeti"

    Uluslararası Enerji Ajansı'nın *Energy and AI* (2025) raporuna göre veri merkezlerinin elektrik tüketiminin 2030'a kadar **iki katından fazla artarak yaklaşık 945 TWh**'e ulaşması bekleniyor. Bu, verimli kod yazmayı, gereksiz yere büyük model kullanmamayı ve "en basit yeterli yöntemi" seçmeyi bir **sürdürülebilirlik** konusu hâline getiriyor (PÇ10, PÇ11). [BVA110](dersler/2-yariyil/bva110-dogal-dil-isleme.md)'da TF-IDF ile büyük dil modelinin karşılaştırılması bu bakış açısını örnekler.

??? info "9. Beceriler: hangi yöne yatırım yapmalı?"

    Dünya Ekonomik Forumu'nun *Future of Jobs Report 2025* raporuna göre:

    - 2030'a kadar yüzde olarak **en hızlı büyüyecek meslek büyük veri uzmanlığıdır**. Yapay zekâ ve makine öğrenmesi uzmanları üçüncü sıradadır.
    - Çalışanların temel becerilerinin **%39**'unun 2030'a kadar değişmesi bekleniyor.
    - Teknolojik beceriler, diğer tüm beceri gruplarından daha hızlı önem kazanıyor. Analitik düşünme, merak ve yaşam boyu öğrenme de öne çıkan beceriler arasında.

## Öğrenciler için çıkarımlar

1. **Temeli sağlam tutun:** SQL, istatistik ve veri temizleme, yapay zekâ çağında da analistin asıl farkıdır. Asistanın yazdığı sorgunun doğru olup olmadığını ancak siz anlayabilirsiniz.
2. **Araçlar arasında geçiş yapabilin:** Rehberin "bir problem, üç araç" yaklaşımı bunun için var.
3. **Yapay zekâyı denetleyerek kullanın:** Sonucu doğrulayın, kişisel veriyi korumaya dikkat edin, kaynağı belirtin.
4. **Anlatın:** Analizin değeri, karar vericiye anlaşılır biçimde aktarıldığında ortaya çıkar ([BVA201](dersler/3-yariyil/bva201-uygulamali-veri-analizi.md)).
5. **Yaşam boyu öğrenin:** Bu sayfadaki rakamların çoğu bir yıl içinde değişecek. Kaynakları takip etmeyi alışkanlık hâline getirin.

## Kaynaklar

??? quote "Kaynakları göster (12)"

    - Stanford HAI (2026). *Artificial Intelligence Index Report 2026*. <https://hai.stanford.edu/ai-index>
    - Stack Overflow (2025). *2025 Developer Survey*. <https://survey.stackoverflow.co/2025/>
    - GitHub (2025). *Octoverse 2025*. <https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/>
    - World Economic Forum (2025). *The Future of Jobs Report 2025*. <https://www.weforum.org/publications/the-future-of-jobs-report-2025/>
    - International Energy Agency (2025). *Energy and AI*. <https://www.iea.org/reports/energy-and-ai>
    - TÜİK (2025). *Yapay Zekâ İstatistikleri, 2025*. <https://data.tuik.gov.tr/>
    - PPC Land (2026, 11 Haziran). *ChatGPT drops to 52.7% as Claude triples its AI traffic share* (Similarweb verisi). <https://ppc.land/chatgpt-drops-to-52-7-as-claude-triples-its-ai-traffic-share>
    - TechTarget (2025). *The big three grab two-thirds of $107B cloud market in Q3* (Synergy Research verisi). <https://www.techtarget.com/searchcloudcomputing/news/366634757/The-big-three-grab-two-thirds-of-107B-cloud-market-in-Q3>
    - Databricks (2025). *Introducing Databricks Free Edition*. <https://www.databricks.com/blog/introducing-databricks-free-edition>
    - Peng, S., Kalliamvakou, E., Cihon, P. ve Demirer, M. (2023). The Impact of AI on Developer Productivity: Evidence from GitHub Copilot. arXiv:2302.06590. <https://arxiv.org/abs/2302.06590>
    - Armbrust, M., Ghodsi, A., Xin, R. ve Zaharia, M. (2021). Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics. *CIDR 2021*. <https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf>
    - Raasveldt, M. ve Mühleisen, H. (2019). DuckDB: an Embeddable Analytical Database. *SIGMOD '19*. <https://doi.org/10.1145/3299869.3320212>
