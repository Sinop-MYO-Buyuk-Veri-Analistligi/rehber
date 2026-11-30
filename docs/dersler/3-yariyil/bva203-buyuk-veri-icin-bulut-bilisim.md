---
title: BVA203 Büyük Veri için Bulut Bilişim
description: Bulut hizmet modelleri, nesne depolama, sunucusuz sorgu, maliyet ve güvenlik; aynı büyük veri sorgusu AWS Athena, Azure Synapse ve Google BigQuery ile.
---

# BVA203 · Büyük Veri için Bulut Bilişim

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Zorunlu</span><span>4 AKTS</span><span>Amazon Web Services · Microsoft Azure · Google Cloud</span></div>

- Kendi sunucun yerine bulutta depola ve işle; kullandıkça öde.
- **Uygulama:** 5 milyon satırlık sorgu AWS Athena, Azure Synapse ve BigQuery ile.
- Maliyet, güvenlik ve KVKK boyutunu birlikte düşün.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ3, PÇ4, PÇ12, PÇ15 · ardından PÇ6, PÇ8, PÇ14</p>
</div>

## Ders neyi öğretir?

**Bulut bilişim**, bilgi işlem kaynaklarının (sunucu, depolama, veritabanı, yapay zekâ hizmetleri) internet üzerinden, **kullandıkça öde** modeliyle kiralanmasıdır.

??? info "Hizmet modelleri"

    | Model | Siz yönetirsiniz | Sağlayıcı yönetir | Örnek |
    |---|---|---|---|
    | **IaaS** (altyapı) | İşletim sistemi, yazılım, veri | Donanım, ağ | Sanal makine (EC2, Azure VM, Compute Engine) |
    | **PaaS** (platform) | Uygulama ve veri | Altyapı + çalışma ortamı | Yönetilen veritabanı, Databricks |
    | **SaaS** (yazılım) | Yalnızca kullanım ve veri | Her şey | Microsoft 365, Google Workspace |
    | **Sunucusuz** (serverless) | Yalnızca kod / sorgu | Ölçekleme dahil her şey | Athena, BigQuery, AWS Lambda |

??? info "Bulutta büyük veri mimarisinin yapı taşları"

    ```mermaid
    flowchart LR
        A[Veri kaynakları<br/>uygulama, sensör, ERP] --> B[Alım<br/>Kafka, Kinesis, Event Hubs, Pub/Sub]
        B --> C[(Nesne depolama<br/>S3 · ADLS · GCS<br/>Parquet / Iceberg)]
        C --> D[İşleme<br/>Spark, Databricks, Glue, Dataflow]
        D --> C
        C --> E[Sorgu ve ambar<br/>Athena · Synapse/Fabric · BigQuery · Snowflake]
        E --> F[Pano ve YZ<br/>Power BI, Looker, ML hizmetleri]
    ```

    **Depolama ile işlemenin ayrılması** bulutun en önemli fikridir. Veri ucuz nesne depolamada durur. İşlem gücü yalnızca sorgu çalıştığında kiralanır. Bu yüzden bir kez yazılan Parquet dosyası Athena, Spark veya BigQuery tarafından ayrı ayrı okunabilir.

??? info "Paylaşılan sorumluluk modeli"

    Sağlayıcı **bulutun güvenliğinden** (veri merkezi, donanım) sorumludur. Siz ise **buluttaki güvenlikten**, yani erişim yetkileri, şifreleme, açık bırakılmış kovalar ve parolalardan sorumlusunuz. Veri sızıntılarının önemli bir kısmı yanlış yapılandırılmış ve herkese açık bırakılmış depolama kovalarından kaynaklanır.

    !!! warning "KVKK: bulut bölgesi = verinin ülkesi"
        Kişisel veriyi yurt dışındaki bir bulut bölgesine (ör. Frankfurt) koymak, KVKK'ya göre **yurt dışına veri aktarımıdır**. 2024 değişikliğiyle aktarım; yeterlilik kararı, uygun güvenceler (ör. Kurul'un ilan ettiği **standart sözleşme** ve imzadan itibaren 5 iş günü içinde Kurum'a bildirim) veya arızi aktarım şartlarına bağlandı. Ayrıntı: [KVKK ve Veri Koruma](../../hukuk-ve-etik/kvkk.md). Bu sayfadaki örnek veri sentetiktir ve kişisel veri içermez.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Bulut kullanımı |
    |---|---|
    | E-ticaret | Kampanya dönemlerinde otomatik ölçeklenen altyapı, tıklama akışı analizi |
    | Bankacılık / sigorta | Risk modellemesi için geçici büyük hesaplama gücü, düzenlemeler gereği hibrit (şirket içi + bulut) mimari |
    | Medya ve oyun | Kullanıcı davranışı analitiği, içerik dağıtımı |
    | Sağlık | Görüntü arşivleri ve araştırma verisi analizi |
    | Kamu | Yerel düzenlemelere uygun "kamu bulutu" çözümleri |
    | Girişimler | Sıfır donanım yatırımıyla veri ve yapay zekâ ürünleri geliştirme |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Bölge / erişilebilirlik alanı | Region / availability zone | Veri merkezlerinin coğrafi konumu |
    | Nesne depolama / kova | Object storage / bucket | Dosyaları adresle saklayan ölçeklenebilir depo |
    | Sunucusuz | Serverless | Sunucu yönetmeden, kullanım başına ödeme |
    | Harici tablo | External table | Verisi depolamada duran, sorgulanabilir tablo tanımı |
    | Kimlik ve erişim yönetimi | IAM | Kimin neye erişebileceğinin yönetimi |
    | En az yetki ilkesi | Least privilege | Yalnızca gereken yetkiyi verme |
    | Kullandıkça öde | Pay-as-you-go | Kullanım kadar ücretlendirme |
    | Taranan veri miktarı | Data scanned | Sunucusuz sorgularda ücretin temel birimi |
    | Bütçe uyarısı | Budget alert | Harcama eşiği aşılınca bildirim |
    | FinOps | FinOps | Bulut maliyetlerinin yönetimi disiplini |
    | Kod olarak altyapı | Infrastructure as Code (IaC) | Kaynakları Terraform vb. ile kodla kurma |
    | Veri yerelliği | Data residency | Verinin belirli bir ülkede tutulması zorunluluğu |

## Uygulama: aynı sorgu, üç bulut

!!! question "Problem"
    [BVA106](../2-yariyil/bva106-buyuk-veri-teknolojileri.md)'da ürettiğiniz **5 milyon satırlık olay verisini** (Parquet, aylara bölümlenmiş, ~66 MB) bulut nesne deposuna yükleyin. Ardından **sunucu kurmadan** SQL ile sorgulayın: ciroya göre ilk 5 ilin görüntüleme, satın alma, ciro ve dönüşüm oranı.

    Beklenen sonuç BVA106'daki tabloyla aynıdır (İstanbul 71.364.871 TL, %7,53 …).

    !!! danger "Başlamadan önce: maliyet güvenliği"
        1. Hesabınızı açar açmaz **bütçe uyarısı** kurun (ör. 5 USD).
        2. Kova adlarındaki `ADINIZ` kısmını kendinize özgü yapın. Kovaları **herkese açık yapmayın**.
        3. Ders bittiğinde oluşturduğunuz kaynakları **silin** (aşağıdaki "Temizlik" adımları).

=== "AWS (S3 + Athena)"

    **1) Yükleme** (AWS CLI):

    ```bash
    --8<-- "ornekler/bva203/aws/01_yukle.sh"
    ```

    **2) Sorgu** (Athena konsolu > Query editor):

    ```sql
    --8<-- "ornekler/bva203/aws/02_athena.sql"
    ```

    **Ücret mantığı:** Athena, sorgunun **taradığı veri miktarına** göre ücretlendirir. Parquet ve bölümleme taranan veriyi, dolayısıyla faturayı küçültür.

    **Temizlik:** `aws s3 rb s3://KOVA --force` ve Athena'da `DROP TABLE karadeniz.olaylar; DROP DATABASE karadeniz;`

=== "Azure (Data Lake + Synapse)"

    **1) Yükleme** (Azure CLI):

    ```bash
    --8<-- "ornekler/bva203/azure/01_yukle.sh"
    ```

    **2) Sorgu** (Synapse Studio > *Built-in* sunucusuz SQL havuzu):

    ```sql
    --8<-- "ornekler/bva203/azure/02_synapse_serverless.sql"
    ```

    **Not:** Microsoft'un veri analitiği yönündeki stratejik platformu **Microsoft Fabric**'tir. Fabric'te aynı Parquet dosyaları bir *Lakehouse*'a yüklenir ve otomatik oluşan SQL uç noktasından sorgulanır. Power BI ile doğrudan bütünleşir.

    **Temizlik:** `az group delete --name rg-karadeniz --yes` (kaynak grubundaki her şeyi siler).

=== "Google Cloud (Cloud Storage + BigQuery)"

    **1) Yükleme** (gcloud CLI):

    ```bash
    --8<-- "ornekler/bva203/gcp/01_yukle.sh"
    ```

    **2) Sorgu** (BigQuery Studio):

    ```sql
    --8<-- "ornekler/bva203/gcp/02_bigquery.sql"
    ```

    **Kredi kartısız deneme:** **BigQuery sandbox** ile, faturalandırma açmadan BigQuery'yi kullanabilirsiniz. Bu durumda Cloud Storage kovası oluşturamazsınız. Bunun yerine Parquet dosyalarını konsoldan *Tablo oluştur > Yükle* seçeneğiyle doğrudan bir BigQuery tablosuna yükleyip aynı sorguyu çalıştırın.

    **Temizlik:** `bq rm -r -f karadeniz` ve `gcloud storage rm -r gs://KOVA`

!!! success "Doğrulama"
    Üç bulut sağlayıcısında hesap gerektiği için sorgular bu rehberin hazırlandığı ortamda bulutta çalıştırılamadı. Ancak her sorgunun SELECT kısmı, `FROM` yerel Parquet ile değiştirilerek DuckDB'de çalıştırıldı ve BVA106'daki sonuçla **birebir aynı** tablo elde edildi. Komutlar sağlayıcıların resmî belgelerindeki söz dizimine göre yazıldı.

??? info "SQL lehçe farklarına dikkat"

    | Konu | Athena (Trino) | Synapse (T-SQL) | BigQuery |
    |---|---|---|---|
    | Tam sayı / tam sayı | **Tam sayı** verir → `CAST(... AS double)` gerekir | `100.0 *` ile ondalığa çevrilir | Her zaman ondalık (`FLOAT64`) |
    | Koşullu sayım | `count_if(koşul)` veya `SUM(CASE ...)` | `SUM(CASE ...)` | `COUNTIF(koşul)` |
    | İlk n satır | `LIMIT 5` | `TOP 5` | `LIMIT 5` |
    | Dosyayı okuma | Harici tablo + `MSCK REPAIR` | `OPENROWSET(BULK ...)` | Harici tablo + `hive_partition_uri_prefix` |

??? info "Neden bu üç sağlayıcı?"

    Synergy Research Group verilerine göre **AWS, Microsoft ve Google** küresel bulut altyapı pazarının yaklaşık üçte ikisini oluşturuyor. Stack Overflow 2025 anketinde de geliştiricilerin en çok kullandığı bulut platformları AWS (%43,3), Microsoft Azure (%26,3) ve Google Cloud'dur (%24,6).

    | | AWS | Azure | Google Cloud |
    |---|---|---|---|
    | Güçlü yanı | En geniş hizmet yelpazesi, pazar lideri | Microsoft ekosistemi (Power BI, Office, Active Directory) | Veri analitiği ve yapay zekâ (BigQuery, Vertex AI) |
    | Sunucusuz SQL | Athena | Synapse serverless / Fabric | BigQuery |
    | Spark | EMR, Glue | Synapse Spark, Fabric, Azure Databricks | Dataproc |
    | Öğrenciler için | Ücretsiz plan ve kredi (2025'ten itibaren 200 USD'ye kadar), AWS Educate | Azure for Students (kredi kartısız kredi) | BigQuery sandbox, ücretsiz deneme kredisi |

    Türkiye'de şirketler genellikle tek bir sağlayıcıyla başlar. Ancak ilanlarda **en az birini derinlemesine bilmek ve kavramların diğerlerine nasıl karşılık geldiğini anlamak** istenir. Bu sayfadaki üçlü tablolar bu eşlemeyi göstermek içindir.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Yapay zekâ için bulut yarışı:** Sağlayıcıların büyüme hızını büyük ölçüde yapay zekâ altyapısı (GPU'lar, model hizmetleri) belirliyor. Veri platformları "yapay zekâya hazır veri" sunmak üzere yeniden tasarlanıyor.
    - **Açık tablo biçimleri:** Apache Iceberg, AWS (S3 Tables), Google (BigLake) ve Snowflake tarafından birinci sınıf destek alıyor. Veri tek yerde durup farklı motorlarla sorgulanabiliyor.
    - **FinOps ve maliyet bilinci:** Bulut faturalarının büyümesiyle maliyet izleme ayrı bir uzmanlık alanı oldu. Bazı iş yükleri maliyet nedeniyle tek makineye (DuckDB) veya şirket içine geri taşınıyor.
    - **Egemen bulut ve veri yerelliği:** Avrupa ve Türkiye'de düzenlemeler nedeniyle verinin ülke içinde tutulması talebi artıyor. Yerli bulut sağlayıcıları ve büyük sağlayıcıların yerel bölge yatırımları gündemde.
    - **Ücretsiz katmanların değişmesi:** AWS, Temmuz 2025'te ücretsiz katmanını yeniledi. Yeni hesaplar artık 6 aylık ücretsiz plan ve kredi ile başlıyor. Koşulları kullanmadan önce mutlaka kontrol edin.

## Kariyer araçları

### Kopya kağıdı: hizmet eşlemesi

| İhtiyaç | AWS | Azure | Google Cloud |
|---|---|---|---|
| Nesne depolama | S3 | Blob Storage / ADLS Gen2 | Cloud Storage |
| Sunucusuz SQL | Athena | Synapse serverless, Fabric | BigQuery |
| Veri ambarı | Redshift | Synapse dedicated, Fabric Warehouse | BigQuery |
| Spark | EMR, Glue | Azure Databricks, Fabric | Dataproc |
| Akış verisi | Kinesis, MSK (Kafka) | Event Hubs | Pub/Sub, Dataflow |
| ETL / orkestrasyon | Glue, Step Functions | Data Factory | Dataflow, Composer |
| Makine öğrenmesi | SageMaker | Azure Machine Learning | Vertex AI |
| Üretken YZ | Bedrock | Azure AI Foundry (Microsoft Foundry) | Vertex AI (Gemini) |
| Pano | QuickSight | Power BI | Looker / Looker Studio |
| Kimlik / yetki | IAM | Microsoft Entra ID, RBAC | IAM |

??? question "Mülakat soruları"

    ??? question "Sunucusuz bir sorgu hizmetinde maliyeti nasıl düşürürsünüz?"
        Veriyi CSV yerine Parquet gibi sütunlu ve sıkıştırılmış biçimde saklarım. Sık filtrelenen sütuna (tarih gibi) göre bölümlerim. `SELECT *` yerine yalnızca gereken sütunları seçerim. Sık kullanılan sonuçları özet tablolara alırım ve bütçe uyarısı kurarım.

    ??? question "Bir kovayı yanlışlıkla herkese açık bırakmanın riski nedir? Nasıl önlenir?"
        İçindeki veri internetteki herkes tarafından indirilebilir. Kişisel veri varsa bu ciddi bir veri ihlalidir ve KVKK'ya göre bildirim yükümlülüğü doğurur. Hesap düzeyinde "genel erişimi engelle" ayarları, en az yetki ilkesi, şifreleme ve düzenli yapılandırma denetimleri ile önlenir.

    ??? question "Hangi bulutu seçeceğinize nasıl karar verirsiniz?"
        Şirketin mevcut ekosistemine (Microsoft ağırlıklıysa Azure), ekibin yetkinliğine, gereken hizmetlere, veri yerelliği ve KVKK gerekliliklerine, maliyete ve destek koşullarına bakarım. Teknik kavramlar sağlayıcılar arasında benzer olduğu için bir bulutta öğrenilen beceri diğerine büyük ölçüde aktarılabilir.

??? note "Sertifikalar (giriş düzeyi)"

    | Sağlayıcı | Temel | Veri / YZ odaklı |
    |---|---|---|
    | AWS | Cloud Practitioner | AI Practitioner, Data Engineer – Associate |
    | Microsoft | AZ-900 Azure Fundamentals | DP-900 Data Fundamentals, AI-901 (AI-900'ün yerini alan sınav) |
    | Google Cloud | Cloud Digital Leader | Associate Data Practitioner |

    Sertifika adları ve sınav kodları sık değişir. Kaydolmadan önce resmî sayfayı kontrol edin. Ayrıntı: [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"Sunucusuz Veri Gölü":** Ortak veri setini Parquet'e çevirip bir bulut nesne deposuna yükleyin. Harici tablolar tanımlayın, üç analitik sorgu yazın ve sorgu başına taranan veriyi ölçün. Aynı sorguları CSV ile tekrarlayıp maliyet farkını raporlayın. Tüm kaynakları kodla kuran bir betik (veya Terraform dosyası) ekleyin.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (12)"

    **Akademik**

    - Armbrust, M. ve diğ. (2021). Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics. *CIDR 2021*. <https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf>
    - Jonas, E. ve diğ. (2019). *Cloud Programming Simplified: A Berkeley View on Serverless Computing*. UC Berkeley. <https://arxiv.org/abs/1902.03383>
    - Reis, J. ve Housley, M. (2022). *Fundamentals of Data Engineering*. O'Reilly.

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - AWS. *Amazon Athena — Parquet ve bölümlenmiş tablolar*. <https://docs.aws.amazon.com/athena/latest/ug/partitions.html>
    - AWS (2025, Temmuz). *AWS Free Tier now offers $200 in credits and 6-month free plan*. <https://aws.amazon.com/about-aws/whats-new/2025/07/aws-free-tier-credits-month-free-plan/>
    - Microsoft. *Synapse serverless SQL ile Parquet sorgulama*. <https://learn.microsoft.com/en-us/azure/synapse-analytics/sql/query-parquet-files>
    - Microsoft. *Microsoft Fabric belgeleri*. <https://learn.microsoft.com/tr-tr/fabric/>
    - Google Cloud. *Hive bölümlenmiş harici veri sorgulama (BigQuery)*. <https://cloud.google.com/bigquery/docs/hive-partitioned-queries>
    - Google Cloud. *BigQuery sandbox*. <https://cloud.google.com/bigquery/docs/sandbox>
    - TechTarget (2025). *The big three grab two-thirds of $107B cloud market in Q3* (Synergy Research verileri). <https://www.techtarget.com/searchcloudcomputing/news/366634757/The-big-three-grab-two-thirds-of-107B-cloud-market-in-Q3>
    - Stack Overflow (2025). *Developer Survey 2025 — Cloud platforms*. <https://survey.stackoverflow.co/2025/technology/>

    **Uygulayıcı deneyimi**

    - Storment, J. R. ve Fuller, M. (2023). *Cloud FinOps* (2. baskı). O'Reilly.
