---
title: Sertifikalar
description: Veri analistleri için Microsoft, Google, AWS, Tableau ve Databricks sertifikaları; 2026 değişiklikleri, ücretsiz eğitim kaynakları ve hangi sertifikayla başlanacağı.
---

# Sertifikalar

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Kasım 2026</span><span>Microsoft · Google · AWS</span><span>Ücretsiz rozetler</span></div>

- Sertifika diplomanın ve portfolyonun yerini tutmaz, ama bir aracı belirli bir düzeyde kullanabildiğinizi bağımsız olarak kanıtlar.
- İlk iş için bir veya iki doğru seçilmiş sertifika yeter: iş zekâsı için PL-300, sıfırdan başlangıç için Google Data Analytics.
- CV'de sertifikanın tam adını, kodunu ve tarihini yazın; yanına o araçla yaptığınız bir proje bağlantısı ekleyin.
</div>

!!! warning "Sertifika programları sık değişir"
    Bu sayfadaki bilgiler **Kasım 2026** itibarıyla kontrol edilmiştir. Sınav kodları, içerikler ve ücretler değişebilir. Kayıt olmadan önce sağlayıcının resmî sayfasını mutlaka kontrol edin.

## Nereden başlamalı?

```mermaid
flowchart TD
    A{Hedefiniz?} -->|Raporlama / iş zekâsı| B[Microsoft PL-300<br>Power BI Data Analyst]
    A -->|Genel veri analistliği,<br>sıfırdan başlangıç| C[Google Data Analytics<br>Professional Certificate]
    A -->|Bulut ve veri mühendisliği| D[AZ-900 / DP-900<br>veya AWS Cloud Practitioner]
    A -->|Yapay zekâ| E[Microsoft AI-901<br>veya AWS AI Practitioner]
    D --> F[DP-700 / AWS Data Engineer<br>/ Google Data Practitioner]
```

## Sağlayıcılara göre sertifikalar

??? info "Microsoft"

    | Sertifika | Sınav | Düzey | Notlar |
    |---|---|---|---|
    | Power BI Data Analyst Associate | **PL-300** | Orta | Veri analisti ve iş zekâsı ilanlarında en sık geçen sertifikalardan. 100 dakikalık sınav. Yıllık ücretsiz çevrim içi değerlendirmeyle yenilenir. |
    | Azure Data Fundamentals | DP-900 | Başlangıç | Temel veri kavramları: ilişkisel ve ilişkisel olmayan veri, analitik iş yükleri. |
    | Azure Fundamentals | AZ-900 | Başlangıç | Bulut kavramları ve Azure hizmetleri. |
    | Azure AI Fundamentals | **AI-901** | Başlangıç | AI-900 sınavı 30 Haziran 2026'da emekliye ayrıldı, yerini AI-901 aldı. |
    | Fabric Analytics Engineer Associate | DP-600 | İleri | Microsoft Fabric ile analitik çözümler. |
    | Fabric Data Engineer Associate | DP-700 | İleri | Fabric'te veri alımı, dönüşümü ve işletimi. |
    | Azure Databricks Data Engineer Associate | DP-750 | İleri | 2026'da beta aşamasında. |

    **2026'daki diğer önemli değişiklikler:** DP-100 (Azure Data Scientist) 1 Haziran 2026'da emekliye ayrıldı, önerilen yeni sınav **AI-300** (MLOps Engineer). AI-102 (Azure AI Engineer) 30 Haziran 2026'da emekliye ayrıldı, yerini **AI-103** aldı. Ajan tabanlı yapay zekâ için yeni **AB-** serisi sınavlar yayımlandı.

    **Ücretsiz hazırlık:** Her sınavın Microsoft Learn'de ücretsiz öğrenme yolları ve deneme değerlendirmesi (*practice assessment*) vardır. Öğrenciler için sınav indirimi koşullarını sınav sayfasında kontrol edin.

??? info "Google"

    | Sertifika | Düzey | Notlar |
    |---|---|---|
    | **Google Data Analytics Professional Certificate** (Coursera) | Başlangıç | Tablo, SQL, R ve Tableau ile uçtan uca analiz. Kendi hızınızda, çevrim içi. Coursera'da maddi yardım (*financial aid*) başvurusu yapılabilir. |
    | Google Advanced Data Analytics Professional Certificate | Orta | Python, istatistik, regresyon ve makine öğrenmesi. |
    | Google Business Intelligence Professional Certificate | Orta | Veri modelleme, ETL ve panolar. |
    | Google Cloud **Data Practitioner** (Associate) | Başlangıç–Orta | BigQuery ve Google Cloud'da veri hazırlama, analiz ve görselleştirme. |
    | Google Cloud Generative AI Leader / Cloud Digital Leader | Başlangıç | Teknik olmayan rollere yönelik temel düzey. |
    | Google Cloud Professional Data Engineer / Machine Learning Engineer | İleri | Deneyim gerektiren profesyonel düzey. |

??? info "Amazon Web Services (AWS)"

    | Sertifika | Düzey | Notlar |
    |---|---|---|
    | AWS Certified **Cloud Practitioner** | Başlangıç | Bulut kavramları ve AWS hizmetlerine genel bakış. |
    | AWS Certified **AI Practitioner** | Başlangıç | Yapay zekâ, makine öğrenmesi ve üretken yapay zekâ kavramları. |
    | AWS Certified **Data Engineer – Associate** | Orta | Veri alımı, dönüşüm, depolama ve veri hattı (*pipeline*) yönetimi. |
    | AWS Certified Machine Learning Engineer – Associate | Orta | Modellerin eğitimi, dağıtımı ve izlenmesi. |

    AWS Skill Builder'daki temel eğitimlerin önemli bir kısmı ücretsizdir. Bulutu ücretsiz denemek için [BVA203](../dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md) sayfasındaki ücretsiz katman notlarına bakın.

??? info "Görselleştirme ve veri platformları"

    | Sertifika | Düzey | Notlar |
    |---|---|---|
    | Tableau Certified Data Analyst | Orta | Tableau ile hazırlama, analiz ve panolar. Tableau Public ile ücretsiz pratik yapılabilir. |
    | Databricks Certified Data Analyst Associate | Orta | Databricks SQL ve lakehouse. Pratik için ücretsiz **Databricks Free Edition** kullanılabilir. |
    | Databricks Certified Data Engineer Associate | Orta | Spark ve Delta Lake ile veri hatları ([BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md)). |
    | Snowflake SnowPro Core | Orta | Bulut veri ambarı temelleri. |

## Ücretsiz eğitim ve rozetler

??? info "Ücretsiz eğitim ve rozet listesi"

    | Kaynak | Ne sunar? |
    |---|---|
    | **BTK Akademi** (<https://www.btkakademi.gov.tr/>) | Türkçe, ücretsiz çevrim içi eğitimler ve katılım sertifikaları (veri bilimi, yapay zekâ, siber güvenlik) |
    | **Kaggle Learn** (<https://www.kaggle.com/learn>) | Python, pandas, SQL, makine öğrenmesi mikro kursları ve tamamlama sertifikaları |
    | **Microsoft Learn** | Tüm Microsoft sınavları için ücretsiz öğrenme yolları |
    | **Google Cloud Skills Boost** | Laboratuvarlı eğitimler ve dijital rozetler |
    | **freeCodeCamp** | "Data Analysis with Python" gibi ücretsiz sertifika programları |

!!! tip "Sertifikayı CV'de nasıl göstermeli?"
    - Sertifikanın **tam adını, kodunu ve tarihini** yazın: *Microsoft Certified: Power BI Data Analyst Associate (PL-300), 2026*.
    - Doğrulama bağlantısını (Credly, Microsoft Learn profili) ekleyin.
    - Sertifikanın yanında, o araçla yaptığınız **bir portfolyo projesine** bağlantı verin. Sertifika "biliyorum" der, proje "yapabiliyorum" der.

## Kaynaklar

??? quote "Kaynakları göster (7)"

    - Microsoft Learn. *Exam and assessment lab retirement*. <https://learn.microsoft.com/en-us/credentials/support/retired-certification-exams>
    - Microsoft Learn. *Microsoft Certified: Power BI Data Analyst Associate*. <https://learn.microsoft.com/en-us/credentials/certifications/data-analyst-associate/>
    - Google Cloud. *Google Cloud Certification*. <https://cloud.google.com/learn/certification>
    - Google. *Google Career Certificates — Data Analytics*. <https://grow.google/certificates/data-analytics/>
    - AWS. *AWS Certification exams*. <https://aws.amazon.com/certification/exams/>
    - Databricks. *Databricks Certification*. <https://www.databricks.com/learn/certification>
    - Tableau. *Tableau Certification*. <https://www.tableau.com/learn/certification>
