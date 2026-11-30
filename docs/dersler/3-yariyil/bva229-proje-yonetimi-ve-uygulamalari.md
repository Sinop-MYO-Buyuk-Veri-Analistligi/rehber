---
title: BVA229 Proje Yönetimi ve Uygulamaları
description: Klasik ve çevik proje yönetimi, veri projelerine özgü süreç (CRISP-DM), kritik yol ve risk yönetimi; aynı veri projesi Jira, Trello ve Microsoft Project/Planner ile.
---

# BVA229 · Proje Yönetimi ve Uygulamaları

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Seçmeli</span><span>3 AKTS</span><span>Jira · Trello · Microsoft Project / Planner</span></div>

- Kapsam, zaman ve riski dengele: şelale, Scrum ve Kanban.
- **Uygulama:** aynı veri projesi Jira, Trello ve Microsoft Project/Planner ile.
- CRISP-DM, kritik yol ve risk kaydı.

</div>

## Ders neyi öğretir?

**Proje**, benzersiz bir ürün veya sonuç üretmek için başlangıcı ve bitişi belli olan geçici bir çalışmadır. Proje yönetimi; kapsamı, zamanı, maliyeti, kaliteyi, riskleri ve paydaşları dengeleme sanatıdır. PMI'ın güncel standardı (PMBOK 7. baskı, 2021), katı süreç adımları yerine **ilkeler ve performans alanları** üzerine kuruludur.

??? info "Yaklaşımlar"

    | Yaklaşım | Temel fikir | Ne zaman uygun? |
    |---|---|---|
    | **Şelale (öngörülü)** | Planla → tasarla → uygula → test et; aşamalar sırayla | Gereksinimler net ve değişmiyorsa (ör. mevzuat uyum projesi) |
    | **Scrum (çevik)** | 1–4 haftalık **sprintlerle** çalışan ürün parçaları; düzenli geri bildirim | Gereksinimler belirsiz ve değişkense |
    | **Kanban (çevik)** | İşi panoda görselleştir, **devam eden iş sayısını sınırla**, akışı iyileştir | Sürekli gelen talepler (rapor istekleri, destek) |
    | **Hibrit** | Üst düzey plan şelale, uygulama çevik | Kurumsal veri projelerinin çoğu |

    Scrum'ın üç rolü (ürün sahibi, Scrum ustası, geliştiriciler), etkinlikleri (sprint planlama, günlük toplantı, sprint gözden geçirme ve retrospektif) ve çıktıları (ürün iş listesi, sprint iş listesi, artım) Scrum Kılavuzu'nda tanımlanır (Schwaber ve Sutherland, 2020).

??? info "Veri projeleri neden farklıdır?"

    Yazılım projesinde ne yapılacağı genellikle bellidir. Veri projesinde ise **verinin ne söyleyeceği önceden bilinmez**: veri kalitesi beklenenden kötü çıkabilir, model hedef başarıya ulaşmayabilir. Bu yüzden veri projeleri **keşif ve deney** içerir ve yinelemeli yönetilir. Sektörde en yaygın süreç modeli **CRISP-DM**'dir (Martínez-Plumed ve diğ., 2021). Büyük veri projelerinin yürütülmesine ilişkin sistematik incelemeler de çevik ve süreç odaklı yaklaşımların birlikte kullanıldığını gösteriyor (Saltz ve Krasteva, 2022).

??? info "Temel araçlar"

    - **İş kırılım yapısı (WBS):** Projeyi yönetilebilir iş paketlerine bölmek.
    - **Kritik yol yöntemi (CPM):** Gecikmesi projeyi geciktirecek görev zinciri.
    - **RACI matrisi:** Her iş için sorumlu, onaylayan, danışılan ve bilgilendirilen kişiler.
    - **Risk kaydı:** Olasılık × etki, önlem ve sorumlu.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 5 örnek"

    | Ortam | Tipik yöntem ve araç |
    |---|---|
    | Yazılım ve teknoloji şirketleri | Scrum/Kanban, Jira |
    | Bankacılık ve telekom | Hibrit; Jira + kurumsal portföy araçları |
    | Kamu ve büyük kurumlar | Şelale ağırlıklı, Microsoft Project, Gantt şemaları |
    | Küçük ekipler ve girişimler | Kanban, Trello, Notion |
    | Danışmanlık | Hibrit; zaman çizelgeleri ve kaynak planlama |

    Veri analisti genellikle bir ekibin üyesidir. Ancak kendi analiz taleplerini önceliklendirmek ve ilerlemeyi görünür kılmak için bu araçları her gün kullanır.

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (13 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Kapsam | Scope | Projenin neyi içerip içermediği |
    | Paydaş | Stakeholder | Projeden etkilenen kişi/grup |
    | İş kırılım yapısı | Work Breakdown Structure (WBS) | İşin parçalara ayrılması |
    | Kilometre taşı | Milestone | Önemli ara hedef |
    | Kritik yol | Critical path | Bolluğu sıfır olan görev zinciri |
    | Bolluk | Float / slack | Projeyi geciktirmeden ertelenebilecek süre |
    | Ürün iş listesi | Product backlog | Önceliklendirilmiş yapılacaklar |
    | Sprint | Sprint | Sabit süreli çalışma dönemi |
    | Kullanıcı hikâyesi | User story | "Bir ... olarak ... istiyorum ki ..." |
    | Hikâye puanı | Story point | Göreli iş büyüklüğü tahmini |
    | Devam eden iş sınırı | WIP limit | Kanban'da aynı anda yürütülen iş sayısı sınırı |
    | Tamamlanma tanımı | Definition of Done | Bir işin "bitti" sayılma ölçütleri |
    | Retrospektif | Retrospective | Sprint sonu süreç iyileştirme toplantısı |

## Uygulama: aynı proje, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva229_kritik_yol_ve_gantt.ipynb) Python örneğini tarayıcıda çalıştırın: [`kritik_yol_ve_gantt`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva229_kritik_yol_ve_gantt.ipynb)

!!! question "Problem"
    [BVA104](../2-yariyil/bva104-makine-ogrenmesinin-temelleri.md)'teki müşteri kaybı modelini gerçek bir şirket projesine dönüştürün. CRISP-DM aşamalarına göre 12 görevlik iş listesi hazırlandı: `ornekler/bva229/proje_is_listesi.csv`. Listede görev, aşama, sorumlu, süre ve bağımlılık bilgileri yer alıyor.

    1. Projenin **toplam süresini ve kritik yolunu** hesaplayın.
    2. Projeyi **üç araçta** kurun: Jira (Scrum), Trello (Kanban) ve Microsoft Project/Planner (Gantt).

**Kritik yol hesabı** (Python; araçlardan bağımsız, test edildi):

```python
--8<-- "ornekler/bva229/kritik_yol_ve_gantt.py"
```

```text
Proje süresi: 27 iş günü
Kritik yol: G01 → G03 → G05 → G06 → G07 → G08 → G10 → G11 → G12
```

![Gantt şeması: kırmızı çubuklar kritik yoldaki görevler](../../assets/gorseller/bva229_gantt.png)

!!! info "Kritik yoldaki sürpriz: KVKK onayı"
    **KVKK değerlendirmesi ve veri erişim onayı (G05)** kritik yolda. Hukuk onayındaki bir haftalık gecikme, model kurulmadan projeyi bir hafta geciktirir. Pano tasarımının (G09) ise 6 gün bolluğu var. Proje yöneticisi bu yüzden ilk gün hukuk birimiyle toplantı ayarlamalı ve pano ekibine esneklik tanıyabilir.

=== "Jira (Scrum)"

    **Jira** (Atlassian; 10 kullanıcıya kadar ücretsiz plan) — <https://www.atlassian.com/software/jira>

    1. **Yeni proje > Scrum** şablonunu seçin.
    2. İş listesini içe aktarın: *Ayarlar > Sistem > Harici sistem içe aktarma > CSV*. `proje_is_listesi.csv` dosyasını seçip `ozet` → *Summary*, `asama` → *Etiket (Label)*, `oncelik` → *Priority*, `sure_gun` → *Original Estimate* olarak eşleyin.
    3. Büyük işleri **Epic** olarak tanımlayın (her CRISP-DM aşaması bir epic). Görevleri ilgili epic'e bağlayın.
    4. **Sprint 1** (2 hafta): G01–G06. **Sprint 2**: G07–G10. **Sprint 3**: G11–G12. Bağımlılıkları *"is blocked by"* bağlantı türüyle girin.
    5. Sprint panosunda işleri *Yapılacak → Devam Ediyor → İncelemede → Tamam* sütunlarında ilerletin. Sprint sonunda **burndown** raporunu inceleyin.
    6. **Timeline** görünümünde epic'lerin zaman çizelgesini ve bağımlılıkları görün.

=== "Trello (Kanban)"

    **Trello** (Atlassian; ücretsiz plan) — <https://trello.com>

    1. Yeni bir pano açın. Listeleri oluşturun: **İş Listesi · Bu Hafta · Devam Ediyor (en fazla 3) · Kontrol · Tamam**. Parantezdeki not, Kanban'ın **WIP sınırıdır**.
    2. Her görevi bir **kart** olarak ekleyin. Kart başlığı `G05 · KVKK değerlendirmesi ve veri erişim onayı` gibi olsun. Ücretsiz planda CSV içe aktarma yoktur. Kartları elle ekleyin veya çok satırlı metni bir listeye yapıştırıp her satırdan kart oluşturma seçeneğini kullanın.
    3. **Etiketlerle** CRISP-DM aşamalarını renklendirin. Kişileri karta atayın, bitiş tarihi girin.
    4. Kartlara **kontrol listesi** ekleyin (ör. G04 için: eksik değer, kopya satır, aykırı değer kontrolleri).
    5. Bağımlılıkları kart açıklamasına "Önce: G03" biçiminde yazın veya bir Power-Up kullanın. Trello bağımlılık yönetiminde Jira ve Project kadar güçlü değildir.
    6. Haftalık olarak **döngü süresini** (kartın "Devam Ediyor"dan "Tamam"a geçiş süresi) gözden geçirin.

=== "Microsoft Project / Planner (Gantt)"

    **Microsoft Project** (masaüstü, lisanslı) ve web tabanlı **Planner**. Microsoft, web üzerindeki Project deneyimini yeni Planner'da birleştirdi. Gantt (zaman çizelgesi) ve bağımlılıklar Planner'ın premium planlarında yer alır.

    1. CSV dosyasını Excel'de açıp *Dosya > Farklı Kaydet > Excel Çalışma Kitabı* olarak kaydedin.
    2. Microsoft Project'te *Dosya > Aç* ile Excel dosyasını seçin. **İçeri Aktarma Sihirbazı**nda `ozet` → *Ad*, `sure_gun` → *Süre*, `onceki_gorevler` → *Öncüller* olarak eşleyin. Öncülleri `G01` yerine görev satır numarasıyla girin; G01 → 1, G03 → 3 gibi.
    3. *Görev > Otomatik Zamanla* seçeneğini açın. Proje başlangıç tarihini girin. Project bitiş tarihini hesaplayacaktır (27 iş günü).
    4. **Gantt Grafiği** görünümünde *Biçim > Kritik Görevler* kutusunu işaretleyin. Kritik yol kırmızıya döner ve Python sonucuyla aynı olmalıdır.
    5. *Kaynak Sayfası*'nda kişileri tanımlayıp görevlere atayın. Aşırı yüklenen kaynakları **kaynak dengeleme** ile çözün.
    6. **Temel plan (baseline)** kaydedin. Proje ilerledikçe planlanan ve gerçekleşeni karşılaştırın.

??? info "Neden bu üç araç?"

    Stack Overflow 2025 anketinde iş birliği araçları arasında **Jira** açık ara ilk sırada (%46,4). **Trello** ise basit Kanban panolarının en yaygın aracıdır (%13,7). **Microsoft Project**, Gantt şeması ve kritik yol hesabı gerektiren kurumsal ve kamu projelerinde standarttır. Üçü birlikte **Scrum, Kanban ve şelale** yaklaşımlarını temsil eder.

    | | Jira | Trello | Microsoft Project / Planner |
    |---|---|---|---|
    | En uygun yaklaşım | Scrum, Kanban | Kanban | Şelale, hibrit |
    | Bağımlılık ve kritik yol | Var (Timeline, bağlantılar) | Sınırlı | Güçlü (Gantt, kritik yol) |
    | Raporlama | Burndown, hız (velocity), kümülatif akış | Basit | Temel plan, kazanılmış değer |
    | Ücretsiz seçenek | Küçük ekipler için | Var | Planner temel sürüm (Microsoft 365 ile) |
    | Öğrenme eğrisi | Orta | Çok kolay | Orta–zor |

    Alternatifler: **GitHub Projects** (kod ile aynı yerde, öğrenciler için ücretsiz), **Notion**, **Asana**, **monday.com**.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Yapay zekâ destekli proje yönetimi:** Jira'da Atlassian Intelligence (Rovo), Microsoft Planner/Project'te Copilot görev oluşturma, özetleme ve risk tahmini gibi işleri destekliyor. Kararı yine proje yöneticisi veriyor.
    - **Veri ürünü yaklaşımı:** Panolar ve modeller "bir kerelik proje" yerine sahibi, kullanıcıları ve yol haritası olan **ürünler** olarak yönetiliyor.
    - **MLOps ve sürekli teslim:** Model projelerinde izleme ve yeniden eğitim, proje planının ayrılmaz parçası oldu ([BVA219](bva219-yapay-zeka-teknolojileri.md)).
    - **Hibrit ve uzaktan çalışma:** Asenkron iletişim, yazılı karar kayıtları ve dijital panolar ekiplerin standart çalışma biçimi hâline geldi.

## Kariyer araçları

### Kopya kağıdı: veri projesi başlangıç kontrol listesi

- [ ] İş sorusu ve **başarı ölçütü** yazılı mı? (ör. "kayıp oranını %10 azalt")
- [ ] Karar verici ve paydaşlar belli mi? (RACI)
- [ ] Veri kaynaklarına erişim ve **KVKK onayı** planlandı mı?
- [ ] "Tamamlandı" tanımı belli mi? (rapor mu, pano mu, canlı model mi?)
- [ ] Kritik yol ve en büyük üç risk belirlendi mi?
- [ ] Ara teslimler (kilometre taşları) ve demo tarihleri takvimde mi?
- [ ] Proje bitince modeli/panoyu kim sahiplenecek ve izleyecek?

??? note "Örnek risk kaydı"

    | Risk | Olasılık | Etki | Önlem | Sorumlu |
    |---|---|---|---|---|
    | Veri kalitesi beklenenden düşük | Yüksek | Yüksek | İlk hafta veri kalitesi raporu (G04) | Veri analisti |
    | KVKK onayının gecikmesi | Orta | Yüksek | İlk gün hukukla toplantı, anonim veriyle başlama | Proje yöneticisi |
    | Model başarı hedefine ulaşmaz | Orta | Orta | Basit kıyas modeli ve erken değerlendirme | Veri bilimci |
    | İş birimi sonucu kullanmaz | Orta | Yüksek | Paydaşları sprint demolarına dahil etme | Ürün sahibi |

??? question "Mülakat soruları"

    ??? question "Scrum ile Kanban arasındaki temel fark nedir?"
        Scrum sabit süreli sprintler, tanımlı roller ve törenlerle çalışır. Sprint içinde kapsam genellikle sabittir. Kanban'da sprint yoktur. İş sürekli akar, devam eden iş sayısı sınırlanır ve akış süresi iyileştirilir. Rapor talepleri gibi sürekli gelen işler için Kanban, yeni bir veri ürünü geliştirmek için Scrum daha uygundur.

    ??? question "Projeniz gecikiyor. Ne yaparsınız?"
        Önce gecikmenin kritik yolda olup olmadığına bakarım. Kritik yolda değilse bolluk içinde tolere edilebilir. Kritik yoldaysa seçenekleri değerlendiririm: kapsamı daraltmak (önce en değerli kısmı teslim etmek), kaynak eklemek, görevleri paralel yürütmek. Gecikmeyi ve seçenekleri erken ve şeffaf biçimde paydaşlara bildiririm.

    ??? question "Bir veri projesinin 'başarısız' olmasının en sık nedenleri nelerdir?"
        Belirsiz iş sorusu, yetersiz veya kalitesiz veri, paydaşların sürece dahil edilmemesi, modelin canlı ortama alınamaması ve sonucun kimse tarafından sahiplenilmemesi. Bu yüzden projenin başında başarı ölçütü ve sahiplik netleştirilmelidir.

??? note "Sertifikalar"

    - **PMI Certified Associate in Project Management (CAPM)** — deneyimsiz başlayanlar için PMI sertifikası.
    - **Professional Scrum Master I (PSM I)** — Scrum.org; ücretsiz *Scrum Open* deneme sınavı vardır.
    - **Atlassian** ücretsiz Jira eğitimleri ve rozetleri (Atlassian University).
    - **Google Project Management** profesyonel sertifika programı (Coursera).

??? note "Portfolyo projesi önerisi"

    > **"Portfolyo Projemin Proje Planı":** Bir sonraki portfolyo projeniz için GitHub Projects'te (ücretsiz) bir Kanban panosu kurun. Görevleri issue olarak açın, kilometre taşları tanımlayın ve proje bitince kısa bir retrospektif yazın. İşverenler planlama ve teslim disiplininin görünmesini önemser.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (12)"

    **Akademik ve standartlar**

    - Project Management Institute (2021). *A Guide to the Project Management Body of Knowledge (PMBOK Guide)* (7. baskı). PMI.
    - Project Management Institute ve Agile Alliance (2017). *Agile Practice Guide*. PMI.
    - Schwaber, K. ve Sutherland, J. (2020). *The Scrum Guide*. Türkçe çevirisi dahil: <https://scrumguides.org/>
    - Martínez-Plumed, F. ve diğ. (2021). CRISP-DM Twenty Years Later: From Data Mining Processes to Data Science Trajectories. *IEEE TKDE, 33*(8), 3048–3061. <https://doi.org/10.1109/TKDE.2019.2962680>
    - Saltz, J. S. ve Krasteva, I. (2022). Current approaches for executing big data science projects—a systematic literature review. *PeerJ Computer Science, 8*, e862. <https://doi.org/10.7717/peerj-cs.862>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - Atlassian. *Jira: CSV ile içe aktarma*. <https://support.atlassian.com/jira-cloud-administration/docs/import-data-from-a-csv-file/>
    - Atlassian. *Kanban ve Scrum rehberleri (Agile Coach)*. <https://www.atlassian.com/agile>
    - Trello. *Trello Guide*. <https://trello.com/guide>
    - Microsoft. *Project ve Planner belgeleri*. <https://support.microsoft.com/en-us/planner>
    - Stack Overflow (2025). *Developer Survey 2025 — Collaboration tools*. <https://survey.stackoverflow.co/2025/technology/>

    **Uygulayıcı deneyimi**

    - Scrum.org. *Blog ve kaynaklar* (sürekli güncellenir). <https://www.scrum.org/resources/blog>
    - Atlassian. *Agile Coach* (sürekli güncellenir). <https://www.atlassian.com/agile>
