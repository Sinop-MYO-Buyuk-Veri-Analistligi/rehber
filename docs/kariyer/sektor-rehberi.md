---
title: Sektör Rehberi
description: Veri analisti, iş zekâsı uzmanı, raporlama uzmanı, veri yöneticisi ve veri tabanı sorumlusu rolleri; bankacılıktan lojistiğe sektörlerde veri problemleri, araçlar ve mevzuat.
---

# Sektör Rehberi

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">5 meslek</span><span>7 sektör</span><span>Aranan beceriler</span></div>

- İlanı okurken unvana değil görev tanımına bakın; unvanlar şirketten şirkete değişir.
- Junior rollerde en çok **SQL, Excel ve bir görselleştirme aracı** beklenir; Python, R ve istatistik kıdemle ağırlık kazanır.
- Sekmelerde her sektörün tipik veri problemleri ve rehberde karşılık gelen dersler.
</div>

## Meslekler: ne yapar, ne kullanır?

Aşağıdaki beş unvan, program bilgi paketinde mezunlar için öngörülen mesleklerdir. Unvanlar şirketten şirkete değişebilir. İlanı okurken unvana değil **görev tanımına** bakın.

??? info "Beş mesleğin günlük işleri, araçları ve dersleri"

    | Meslek | Günlük işler | Sık kullanılan araçlar | En ilgili dersler |
    |---|---|---|---|
    | **Veri analisti** (*data analyst*) | İş sorusunu netleştirme, veri çekme ve temizleme, analiz, bulguları anlatma | SQL, Excel, Python veya R, Power BI/Tableau | [BVA103](../dersler/1-yariyil/bva103-veri-bilimi.md), [BVA107](../dersler/1-yariyil/bva107-istatistik-ve-olasilik.md), [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) |
    | **İş zekâsı uzmanı** (*BI specialist / developer*) | Veri modelleri ve panolar kurma, KPI tanımlama, rapor otomasyonu | Power BI (DAX, Power Query), Tableau, SQL, veri ambarı | [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md), [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md) |
    | **Raporlama uzmanı** (*reporting specialist*) | Düzenli yönetim ve mevzuat raporları, veri doğruluğu kontrolü | Excel, SQL, Power BI, raporlama sunucuları | [BVA113](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md), [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) |
    | **Veri yöneticisi** (*data steward / data management specialist*) | Veri kalitesi kuralları, veri sözlüğü ve kataloğu, erişim yetkileri, KVKK uyumu | SQL, veri kataloğu araçları, Excel, iş akışı araçları | [BVA103](../dersler/1-yariyil/bva103-veri-bilimi.md), [BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md), [KVKK](../hukuk-ve-etik/kvkk.md) |
    | **Veri tabanı sorumlusu** (*junior DBA / database specialist*) | Şema tasarımı, yedekleme, performans ve indeks, kullanıcı yetkileri | PostgreSQL, SQL Server, MySQL, Oracle, bulut veritabanları | [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md), [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md), [BVA203](../dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md) |

### Kariyer basamakları

```mermaid
flowchart LR
    A[Stajyer / İME] --> B[Junior analist<br>0–2 yıl]
    B --> C[Analist / Uzman<br>2–5 yıl]
    C --> D[Kıdemli analist]
    D --> E[Ekip lideri /<br>Analitik yöneticisi]
    C --> F[Veri mühendisi]
    C --> G[Veri bilimci]
    C --> H[Analitik mühendisi<br>analytics engineer]
```

Junior rollerde en çok **SQL, Excel ve bir görselleştirme aracı** beklenir. Python veya R, istatistik ve iş bilgisi kıdem arttıkça ağırlık kazanır. Veri bilimci rollerinde istatistik ve makine öğrenmesi derinliği, veri mühendisliğinde ise büyük veri ve bulut becerileri öne çıkar.

??? info "Yapay zekâ analist işini nasıl değiştiriyor?"
    Kod yazma, sorgu taslağı hazırlama ve özetleme gibi işler yapay zekâ asistanlarıyla hızlanıyor. Bu nedenle değer, **doğru soruyu sormaya, sonucu doğrulamaya ve iş kararına bağlamaya** kayıyor. Asistanın ürettiği sorguyu okuyup hatasını bulabilmek için temel SQL ve istatistik bilgisi her zamankinden önemli ([BVA118](../dersler/2-yariyil/bva118-uretken-yapay-zekalar.md)).

## Sektörlere göre veri problemleri

=== "Bankacılık ve finans"

    | Problem | Yöntem | Rehberdeki karşılığı |
    |---|---|---|
    | Kredi riski skorlama | Lojistik regresyon, ağaç modelleri | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md) |
    | Dolandırıcılık tespiti | Aykırı değer analizi, ağ analizi | [BVA205](../dersler/3-yariyil/bva205-sosyal-ag-analizi.md) |
    | Müşteri kaybı ve kampanya | RFM, bölütleme | [BVA102](../dersler/2-yariyil/bva102-veri-madenciligi.md) |
    | Yasal raporlama | SQL, otomatik raporlar | [BVA113](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md) |

    **Mevzuat:** BDDK düzenlemeleri (ör. bilgi sistemleri ve elektronik bankacılık hizmetleri), KVKK ve banka sırrı. Model kararlarının açıklanabilir olması beklenir.

=== "E-ticaret ve perakende"

    | Problem | Yöntem | Rehberdeki karşılığı |
    |---|---|---|
    | Talep ve satış tahmini | Zaman serisi (ETS, ARIMA) | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md) |
    | Müşteri bölütleme | RFM, k-ortalamalar | [BVA102](../dersler/2-yariyil/bva102-veri-madenciligi.md) |
    | Kampanya etkisi, A/B testi | Hipotez testi | [BVA107](../dersler/1-yariyil/bva107-istatistik-ve-olasilik.md) |
    | Yorum analizi | Duygu analizi, büyük dil modelleri | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md) |
    | Kârlılık ve iade | Kategori × kanal analizi | [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) |

    **Mevzuat:** KVKK, ticari elektronik ileti onayı (İYS), elektronik ticaret düzenlemeleri.

=== "Enerji"

    | Problem | Yöntem | Rehberdeki karşılığı |
    |---|---|---|
    | Elektrik yükü ve tüketim tahmini | Zaman serisi, makine öğrenmesi | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md) |
    | Akıllı sayaç verisi | Büyük veri işleme | [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md) |
    | Kayıp-kaçak tespiti | Aykırı değer, sınıflandırma | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md) |
    | Yenilenebilir üretim tahmini | Hava durumu verisiyle regresyon | [BVA109](../dersler/1-yariyil/bva109-matematik.md) |

    **Mevzuat:** EPDK düzenlemeleri. Sektör sürdürülebilirlik ve yeşil dönüşüm raporlamasıyla da yakından ilişkilidir (PÇ11).

=== "Sağlık"

    | Problem | Yöntem | Rehberdeki karşılığı |
    |---|---|---|
    | Hastane kapasite ve randevu planlama | Tahmin, optimizasyon | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md) |
    | Hasta memnuniyeti anketleri | Güvenirlik, ANOVA | [BVA121](../dersler/1-yariyil/bva121-arastirma-yontem-ve-teknikleri.md) |
    | Tıbbi görüntü ve belge işleme | Derin öğrenme, OCR | [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md), [BVA219](../dersler/3-yariyil/bva219-yapay-zeka-teknolojileri.md) |

    **Mevzuat:** Sağlık verisi KVKK'da **özel nitelikli kişisel veridir** ve daha sıkı kurallara tabidir ([KVKK](../hukuk-ve-etik/kvkk.md)). Sağlık Bakanlığı düzenlemeleri ve hasta mahremiyeti esastır.

=== "Üretim"

    | Problem | Yöntem | Rehberdeki karşılığı |
    |---|---|---|
    | Kestirimci bakım | Sensör verisi, sınıflandırma | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md) |
    | Kalite kontrol | İstatistiksel süreç kontrolü, görüntü işleme | [BVA107](../dersler/1-yariyil/bva107-istatistik-ve-olasilik.md), [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md) |
    | Verimlilik (OEE) panoları | İş zekâsı | [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) |

    **Bağlam:** Endüstri 4.0 ve nesnelerin interneti (IoT) projeleri. İş sağlığı ve güvenliği verileri de analiz konusudur (PÇ2).

=== "Lojistik"

    | Problem | Yöntem | Rehberdeki karşılığı |
    |---|---|---|
    | Teslimat süresi tahmini | Regresyon | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md) |
    | Rota ve depo optimizasyonu | Graf algoritmaları, doğrusal programlama | [BVA105](../dersler/1-yariyil/bva105-veri-yapilari-ve-algoritmalar.md), [BVA109](../dersler/1-yariyil/bva109-matematik.md) |
    | Operasyon panoları | KPI, gerçek zamanlı veri | [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) |
    | Belge işleme (irsaliye, fatura) | OCR | [BVA219](../dersler/3-yariyil/bva219-yapay-zeka-teknolojileri.md) |

=== "Telekom, kamu ve diğer"

    - **Telekomünikasyon:** Abone kaybı, şebeke trafiği, kampanya analizi. BTK düzenlemelerine tabidir.
    - **Kamu:** TÜİK ve bakanlık istatistikleri, belediyelerde akıllı şehir uygulamaları, açık veri portalları ([Açık Veri Setleri](../kaynaklar/acik-veri-setleri.md)).
    - **Medya ve dijital pazarlama:** Sosyal medya analizi, etkileyici (influencer) ağları, kampanya ölçümü ([BVA205](../dersler/3-yariyil/bva205-sosyal-ag-analizi.md)).
    - **Turizm, tarım ve balıkçılık (Karadeniz bağlamı):** Doluluk ve talep tahmini, ziyaretçi yorumlarının analizi, av ve hasat verilerinin raporlanması. Yerel kurumlar ve kooperatifler İME ve proje için iyi başlangıç noktalarıdır.

## İlanlarda en çok aranan beceriler

Stack Overflow 2025 Geliştirici Anketi'nde en yaygın kullanılan diller arasında **SQL (%58,6)** ve **Python (%57,9)** yer alır. En yaygın veritabanı **PostgreSQL (%55,6)**, en yaygın bulut platformu **AWS (%43,3)**'tür. Veri analisti ilanlarında bunlara ek olarak sıklıkla şu beceriler aranır:

| Teknik beceriler | İnsan becerileri |
|---|---|
| SQL (JOIN, GROUP BY, pencere fonksiyonları) | Soruyu netleştirme ve varsayımları yazma |
| Excel (pivot, XLOOKUP, SUMIFS) | Bulguları sade dille anlatma (yönetici özeti) |
| Power BI veya Tableau | Takım çalışması ve iş takibi (Jira, Trello) |
| Python (pandas) veya R | İngilizce teknik okuma |
| Temel istatistik ve A/B testi | Etik ve veri gizliliği duyarlılığı |

## Kaynaklar

??? quote "Kaynakları göster (5)"

    - Sinop Üniversitesi. *Büyük Veri Analistliği Programı — Mesleki Profiller*. <https://obs.sinop.edu.tr/oibs/bologna/progOccupationalProf.aspx?lang=tr&curSunit=8152>
    - Stack Overflow (2025). *2025 Developer Survey*. <https://survey.stackoverflow.co/2025/>
    - Davenport, T. H. ve Patil, D. J. (2022). Is Data Scientist Still the Sexiest Job of the 21st Century? *Harvard Business Review*. <https://hbr.org/2022/07/is-data-scientist-still-the-sexiest-job-of-the-21st-century>
    - Reis, J. ve Housley, M. (2022). *Fundamentals of Data Engineering*. O'Reilly.
    - Kelleher, J. D. ve Tierney, B. (2018). *Data Science*. MIT Press Essential Knowledge Series.
