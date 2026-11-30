---
title: Yapay Zekâ Etiği ve AB Yapay Zekâ Yasası
description: Sorumlu yapay zekâ ilkeleri, yanlılık ve adalet ölçütleri (uygulamalı), model kartları, AB Yapay Zekâ Yasası ve 2026 Dijital Omnibus takvimi, Türkiye Yapay Zekâ Eylem Planı 2026–2030.
---

# Yapay Zekâ Etiği ve AB Yapay Zekâ Yasası

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">AB Yapay Zekâ Yasası</span><span>Dijital Omnibus 2026</span><span>PÇ8</span></div>

- Analist modelin verisini hazırlar, sonucunu raporlar: yapay zekânın **adil, şeffaf ve hesap verebilir** kullanılması onun da sorumluluğudur.
- Uygulama: müşteri kaybı modelinde demografik eşitlik ve fırsat eşitliği farkı Python ile hesaplanır.
- AB Yasası sistemleri risk düzeyine göre düzenler; Dijital Omnibus ile takvim 2026'da güncellendi.
</div>

!!! warning "Bu sayfa hukuki danışmanlık değildir"
    Mevzuat bilgileri **Kasım 2026** itibarıyla günceldir. Somut durumlarda kurumunuzun hukuk birimine danışın.

## Neden önemli?

Stanford Üniversitesi'nin *AI Index 2026* raporuna göre kuruluşların yapay zekâ kullanım oranı **%88**'e ulaştı. Aynı raporda kamuya bildirilen yapay zekâ kaynaklı olay sayısının bir yılda **233'ten 362'ye** yükseldiği belirtiliyor. Yapay zekâ yaygınlaştıkça yanlış veya adaletsiz kararların etkisi de büyüyor.

## Sorumlu yapay zekâ ilkeleri

??? info "Ortak ilkeler tablosu"

    Uluslararası çerçevelerin (OECD Yapay Zekâ İlkeleri 2019, 2024 güncellemesi; UNESCO Yapay Zekâ Etiği Tavsiyesi 2021) ortak ilkeleri:

    | İlke | Analist için soru |
    |---|---|
    | **Adalet ve ayrımcılık yasağı** | Model farklı gruplara (cinsiyet, yaş, bölge) sistematik olarak farklı davranıyor mu? |
    | **Şeffaflık ve açıklanabilirlik** | Karardan etkilenen kişiye kararın gerekçesi anlatılabilir mi? |
    | **Hesap verebilirlik** | Model hata yaptığında sorumlu kim? Kararlar kayıt altında mı? |
    | **Gizlilik** | Model gereğinden fazla kişisel veri kullanıyor mu? ([KVKK](kvkk.md)) |
    | **Güvenlik ve sağlamlık** | Veri değişince (ör. yeni kampanya dönemi) model hâlâ doğru çalışıyor mu? |
    | **İnsan gözetimi** | Kritik kararlarda son sözü bir insan söyleyebiliyor mu? |
    | **Sürdürülebilirlik** | Büyük modellerin enerji maliyeti, elde edilen faydayla orantılı mı? (PÇ11) |

## Yanlılık nereden gelir?

??? info "Yanlılık kaynakları tablosu"

    | Yanlılık türü | Açıklama | Örnek |
    |---|---|---|
    | **Tarihsel** (*historical bias*) | Veri, geçmişteki adaletsiz kararları yansıtır | Geçmişte belirli bölgelere az kredi verilmişse model bunu "öğrenir" |
    | **Temsil** (*representation bias*) | Bazı gruplar veride az bulunur | Ses tanıma modelinin yaşlı kullanıcılarda daha çok hata yapması |
    | **Ölçüm** (*measurement bias*) | Hedef değişken, ölçülmek isteneni tam yansıtmaz | "Sağlık ihtiyacı" yerine "sağlık harcaması"nı hedef almak |
    | **Vekil değişken** (*proxy*) | Korunan özellik çıkarılsa bile başka değişkenler onu taşır | Posta kodu, meslek veya alışveriş kategorisinin cinsiyet veya gelirle ilişkili olması |

## Uygulama: adalet ölçütlerini hesaplamak

!!! question "Görev"
    [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md)'teki müşteri kaybı modeli, "kaybedilecek" dediği müşterilere indirim kuponu gönderecek. Kupon bir fayda olduğu için kadın ve erkek müşteriler arasında (1) **seçilme oranı** ve (2) gerçekten kaybedilecek müşterileri **yakalama oranı** (duyarlılık) karşılaştırılsın.

**Demografik eşitlik farkı** iki grubun pozitif tahmin oranları arasındaki farktır:

$$
\Delta_{DE} = P(\hat{y}=1 \mid A=\text{K}) - P(\hat{y}=1 \mid A=\text{E})
$$

**Fırsat eşitliği farkı** ise yalnızca gerçekten pozitif olanlar (*y* = 1) arasında duyarlılık farkıdır (Hardt ve diğ., 2016):

$$
\Delta_{FE} = P(\hat{y}=1 \mid y=1, A=\text{K}) - P(\hat{y}=1 \mid y=1, A=\text{E})
$$

??? example "Python kodunu göster"

    ```python
    --8<-- "ornekler/etik/adalet_olcutleri.py"
    ```

**Sonuçlar (test kümesi, 291 müşteri):**

| Model | Seçilme oranı E / K | Duyarlılık E / K | Demografik eşitlik farkı | Fırsat eşitliği farkı |
|---|---|---|--:|--:|
| Cinsiyet dahil | 0,225 / 0,264 | 0,429 / 0,518 | +0,039 | +0,089 |
| Cinsiyet hariç | 0,238 / 0,236 | 0,464 / 0,464 | −0,003 | 0,000 |

**Yorum:**

- Cinsiyet modele dahilken kadın müşterilerin kupon alma ve "yakalanma" olasılığı biraz daha yüksek. Fark küçük, ancak test kümesi de küçük (grup başına yaklaşık 145 kişi). Bu boyutta farklar rastlantısal da olabilir. Gerçek projelerde güven aralıkları da raporlanmalıdır.
- Seçilme oranlarının birbirine oranı 0,85'tir. ABD istihdam uygulamasından gelen **beşte dört kuralı** (*four-fifths rule*) bu oranın 0,80'in altına düşmesini ayrımcılık işareti olarak kabul eder. Bu, yalnızca kaba bir uyarı eşiğidir.
- Bu **sentetik** veride cinsiyet diğer değişkenlerle ilişkili olmadığı için cinsiyeti çıkarmak farkı kapatıyor. Gerçek verilerde ise vekil değişkenler aynı bilgiyi taşıyabilir. Bu nedenle "korunan özelliği çıkardım, model adil" demek **yeterli değildir**. Farkı her zaman ölçün.

??? info "Hangi adalet ölçütü doğru?"
    Tek bir doğru ölçüt yoktur. Grupların gerçek pozitif oranları farklıysa, demografik eşitlik ile fırsat eşitliği **aynı anda** sağlanamayabilir. Bu bir teknik seçim değil, **değer seçimidir**. Kararı paydaşlarla birlikte verin ve gerekçesini belgeleyin.

## Model kartı ve veri kartı

**Model kartı** (*model card*), bir modelin amacını, eğitim verisini, başarısını, grup bazında sonuçlarını ve sınırlılıklarını özetleyen kısa belgedir (Mitchell ve diğ., 2019). **Veri kartı** (*datasheet for datasets*) aynı işi veri seti için yapar (Gebru ve diğ., 2021).

??? example "Model kartı örneği ve veri kartı"

    ```markdown
    # Model Kartı: Müşteri Kaybı Modeli v1

    - **Amaç:** 3 ay içinde alışverişi bırakma olasılığı yüksek müşterilere hatırlatma kuponu
    - **Kapsam dışı:** Kredi, fiyat veya hizmet reddi kararlarında kullanılamaz
    - **Veri:** 970 müşteri, 2024–2025 sipariş geçmişi (sentetik); etiket 2026 Q1
    - **Başarı (test):** Doğruluk 0,735 · AUC 0,748
    - **Grup sonuçları:** Duyarlılık E 0,429 / K 0,518 (cinsiyet dahil model)
    - **Sınırlılıklar:** Kampanya dönemlerinde davranış değişir; aylık izlenmeli
    - **Sorumlu:** Analitik ekibi · Gözden geçirme: her çeyrek
    ```

## AB Yapay Zekâ Yasası

AB Yapay Zekâ Yasası (*AI Act*, Tüzük 2024/1689), yapay zekâ sistemlerini **risk düzeyine** göre düzenleyen dünyadaki ilk kapsamlı yasadır. AB pazarına ürün veya hizmet sunan, ya da çıktısı AB'de kullanılan sistemler için **Türk şirketlerini de** etkileyebilir.

??? info "Risk düzeyleri ve yükümlülükler"

    | Risk düzeyi | Örnekler | Kural |
    |---|---|---|
    | **Kabul edilemez** | Sosyal puanlama, kişinin zaafını istismar eden manipülasyon, iş yerinde ve okulda duygu tanıma (istisnalar hariç) | **Yasak** |
    | **Yüksek risk** | İşe alımda CV eleme, kredi skorlama, sınav değerlendirme, kritik altyapı | Risk yönetimi, veri yönetişimi, teknik belge, kayıt tutma, insan gözetimi, doğruluk |
    | **Şeffaflık riski** | Sohbet robotları, derin sahte (*deepfake*) içerik, yapay zekâ ile üretilmiş metin ve görseller | Kullanıcıya yapay zekâ ile etkileşimde olduğunu bildirme, içeriği işaretleme |
    | **Minimal risk** | Spam filtreleri, oyunlar, öneri sistemlerinin çoğu | Ek yükümlülük yok, gönüllü davranış kuralları |

    Yasaklanan uygulamalar için ceza, **35 milyon avroya** veya dünya çapındaki yıllık cironun **%7'sine** kadar çıkabilir.

??? info "Takvim: 2026 Dijital Omnibus ile güncellenmiş hâli"

    Yasa, **Dijital Omnibus** düzenlemesiyle (Tüzük 2026/1744, AB Resmî Gazetesi 24 Temmuz 2026, yürürlük 27 Temmuz 2026) değiştirildi. Yüksek riskli sistemlere ilişkin tarihler ertelendi, yeni yasaklar eklendi:

    | Tarih | Ne başladı / başlayacak? |
    |---|---|
    | 1 Ağustos 2024 | Yasa yürürlüğe girdi |
    | 2 Şubat 2025 | Yasaklı uygulamalar ve **yapay zekâ okuryazarlığı** hükmü (Omnibus ile "sağlama" yükümlülüğü, Komisyon ve üye devletlerin "destekleme ve kolaylaştırma" görevine dönüştürüldü) |
    | 2 Ağustos 2025 | Genel amaçlı yapay zekâ (GPAI) modelleri yükümlülükleri (Omnibus ile değişmedi) |
    | **2 Ağustos 2026** | **Şeffaflık yükümlülükleri** (md. 50): sohbet robotu bildirimi, derin sahte içerik etiketleme |
    | **2 Aralık 2026** | Piyasadaki mevcut sistemler için yapay zekâ içeriğini makinece okunabilir işaretleme (filigran) geçiş süresinin sonu. **Yeni yasak:** rıza dışı mahrem görüntü üreten ("çıplaklaştırma") sistemler ve yapay zekâ ile üretilmiş çocuk istismarı içeriği |
    | **2 Aralık 2027** | Ek III **yüksek riskli** sistemler (istihdam, eğitim, kredi vb.) için yükümlülükler (önceki tarih: 2 Ağustos 2026) |
    | **2 Ağustos 2028** | Ek I kapsamındaki ürünlere gömülü yüksek riskli sistemler (oyuncak, tıbbi cihaz, makine) (önceki tarih: 2 Ağustos 2027) |
    | 2 Ağustos 2030 | Kamu otoritelerince kullanılan mevcut yüksek riskli sistemler |

    Omnibus ayrıca KOBİ'lere tanınan bazı kolaylıkları **küçük orta ölçekli işletmelere** (*small mid-caps*) genişletti. Yanlılığı tespit ve düzeltmek amacıyla özel nitelikli kişisel veri işlenmesini ise **"kesin gereklilik"** şartına bağladı.

## Türkiye'de durum

??? info "Eylem planı, yasal düzenleme ve KVKK"

    - **Türkiye Yapay Zekâ Eylem Planı (2026–2030):** 2026/9 sayılı Cumhurbaşkanlığı Genelgesi ile yürürlüğe girdi (Resmî Gazete, **18.08.2026**, sayı 33344). Sanayi ve Teknoloji Bakanlığı koordinasyonunda yürütülen plan, 2021–2025 Ulusal Yapay Zekâ Stratejisi'nin devamıdır. **"Fark Et, İstifade Et, Üret ve Yönet"** başlıklı dört eksende 16 öncelikli eylemden oluşur. Yayımlanan özetlere göre hedefler arasında **10.000 ileri düzey yapay zekâ uzmanı** yetiştirmek, 2030'a kadar en az **1 gigavat** veri merkezi kapasitesi, kamu yatırım programında yapay zekâ projelerine en az **%2** pay ve öncelikli sektörlerde **düzenleyici deneme alanları** (*regulatory sandbox*) bulunur. Yüksek etkili sistemler için algoritmik etki değerlendirmesi ve model kartı gibi risk temelli yönetişim araçları da planın yönetişim ekseninde yer alır.
    - **Yasal düzenleme:** Bu sayfanın hazırlandığı tarihte Türkiye'de yapay zekâya özgü kapsamlı bir kanun yürürlükte değildir. TBMM'ye yapay zekâya ilişkin kanun teklifleri sunulmuş ve konu Meclis'te araştırma komisyonu düzeyinde ele alınmıştır. Uygulamada KVKK, tüketici, rekabet, fikir ve sanat eserleri ile sektörel (bankacılık, sağlık) düzenlemeler uygulanır.
    - **KVKK:** Kurum, 2025'te üretken yapay zekâ ve kişisel verilerin korunması rehberini yayımladı ([KVKK](kvkk.md)).

## Analist için etik kontrol listesi

- [ ] Modelin **amacı ve kapsam dışı** kullanımları yazılı mı?
- [ ] Eğitim verisi hedef kitleyi **temsil ediyor** mu? Az temsil edilen grup var mı?
- [ ] Başarı ölçütleri **grup bazında** (cinsiyet, yaş grubu, bölge) raporlandı mı?
- [ ] Kişiler hakkında olumsuz sonuç doğuran kararlarda **insan gözetimi** var mı?
- [ ] Model kararlarının **gerekçesi** etkilenen kişiye açıklanabilir mi?
- [ ] Model düzenli olarak **izleniyor** mu (veri kayması, başarı düşüşü)?
- [ ] Bir **model kartı** hazırlandı mı?

## Kaynaklar

??? quote "Kaynakları göster (15)"

    **Akademik**

    - Mitchell, M. ve diğ. (2019). Model Cards for Model Reporting. *FAT\* '19*. <https://doi.org/10.1145/3287560.3287596>
    - Gebru, T. ve diğ. (2021). Datasheets for Datasets. *Communications of the ACM*, 64(12), 86–92. <https://doi.org/10.1145/3458723>
    - Hardt, M., Price, E. ve Srebro, N. (2016). Equality of Opportunity in Supervised Learning. *NeurIPS 29*. <https://arxiv.org/abs/1610.02413>
    - Barocas, S., Hardt, M. ve Narayanan, A. (2023). *Fairness and Machine Learning: Limitations and Opportunities*. MIT Press. Ücretsiz: <https://fairmlbook.org/>
    - Obermeyer, Z., Powers, B., Vogeli, C. ve Mullainathan, S. (2019). Dissecting racial bias in an algorithm used to manage the health of populations. *Science*, 366(6464), 447–453. <https://doi.org/10.1126/science.aax2342>
    - Stanford HAI (2026). *Artificial Intelligence Index Report 2026*. <https://hai.stanford.edu/ai-index>

    **Resmî belgeler**

    - Regulation (EU) 2024/1689 (Artificial Intelligence Act). <https://eur-lex.europa.eu/eli/reg/2024/1689/oj>
    - Regulation (EU) 2026/1744 (Digital Omnibus on AI). AB Resmî Gazetesi, 24.07.2026.
    - OECD (2024). *Recommendation of the Council on Artificial Intelligence* (2019, 2024 güncellemesi). <https://oecd.ai/en/ai-principles>
    - UNESCO (2021). *Recommendation on the Ethics of Artificial Intelligence*. <https://www.unesco.org/en/artificial-intelligence/recommendation-ethics>
    - Türkiye Yapay Zekâ Eylem Planı (2026–2030) ile ilgili 2026/9 sayılı Cumhurbaşkanlığı Genelgesi (Resmî Gazete, 18.08.2026, 33344). <https://www.resmigazete.gov.tr/>
    - Sanayi ve Teknoloji Bakanlığı. *Türkiye Yapay Zekâ Eylem Planı 2026–2030*. <https://www.sanayi.gov.tr/yapayzekaeylemplani>

    **Sektörel ve uygulayıcı**

    - Cooley (2026). *Digital AI Omnibus Delays Key Deadlines, Introduces New Rules*. <https://cdp.cooley.com/digital-ai-omnibus-delays-key-deadlines-introduces-new-rules/>
    - QNB Invest (2026). *Türkiye'nin Yapay Zekâ Eylem Planı: 2030'a Uzanan Yeni Yol Haritası*. <https://www.qnbinvest.com.tr/investodak/qnbarastirma/turkiyenin-yapay-zek-eylem-plani-2030a-uzanan-yeni-yol-haritasi>
    - Microsoft. *Fairlearn* (açık kaynak adalet ölçüm kütüphanesi). <https://fairlearn.org/>
