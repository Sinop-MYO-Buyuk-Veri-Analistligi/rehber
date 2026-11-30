---
title: KVKK ve Veri Koruma
description: Veri analistleri için 6698 sayılı KVKK; 7499 sayılı Kanunla gelen 2024 değişiklikleri, üniversiteleri kapsayan 2026/1301 sayılı İlke Kararı, yurt dışına aktarım, üretken yapay zekâ rehberi, 2026 idari para cezaları ve takma ad / k-anonimlik uygulaması.
---

# KVKK ve Veri Koruma

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">6698 sayılı Kanun</span><span>Kasım 2026</span><span>PÇ8</span></div>

- Müşteri, hasta, öğrenci ve çalışan kayıtları kişisel veridir; KVKK'yı bilmek mesleğin temel gereklerinden biridir.
- Yurt dışındaki bir bulut, analiz ya da yapay zekâ aracına kişisel veri yüklemek **yurt dışına aktarım** sayılabilir.
- Paylaşmadan önce takma ad, toplulaştırma ve k-anonimlik: uygulaması sayfada Python ile.
</div>

!!! warning "Bu sayfa hukuki danışmanlık değildir"
    Sayfa, veri analistlerine temel kavramları ve iyi uygulamaları tanıtmak için hazırlanmıştır. Somut durumlarda kurumunuzun hukuk birimine veya veri koruma sorumlusuna danışın. Mevzuat bilgileri **Kasım 2026** itibarıyla günceldir.

## Temel kavramlar

??? abstract "Kavram tablosu"

    | Kavram | Anlamı | Analist için örnek |
    |---|---|---|
    | **Kişisel veri** | Kimliği belirli veya **belirlenebilir** gerçek kişiye ilişkin her türlü bilgi | Ad, telefon, e-posta, müşteri no, IP adresi, konum |
    | **Özel nitelikli kişisel veri** | Irk, etnik köken, siyasi düşünce, felsefi inanç, din, mezhep, kılık kıyafet, dernek/vakıf/sendika üyeliği, **sağlık**, cinsel hayat, ceza mahkûmiyeti, **biyometrik ve genetik** veri | Hastane kayıtları, parmak izi, yüz tanıma verisi |
    | **Veri sorumlusu** | Verinin işlenme amacını ve yöntemini belirleyen kişi veya kurum | Müşteri verisini toplayan e-ticaret şirketi |
    | **Veri işleyen** | Veri sorumlusu adına veriyi işleyen kişi veya kurum | Şirketin anket verisini analiz eden ajans, bulut sağlayıcısı |
    | **Açık rıza** | Belirli bir konuya ilişkin, bilgilendirilmeye dayanan ve özgür iradeyle açıklanan rıza | Pazarlama e-postası onayı |
    | **Aydınlatma yükümlülüğü** | Veri toplanırken kişiye amacın, aktarılacak tarafların ve haklarının bildirilmesi | Web formundaki aydınlatma metni |
    | **Anonimleştirme** | Verinin başka verilerle eşleştirilse bile kişiyle **hiçbir şekilde** ilişkilendirilemez hâle getirilmesi | Toplulaştırılmış il bazında satış tablosu |
    | **Takma ad** (*pseudonymization*) | Doğrudan tanımlayıcının bir kodla değiştirilmesi. Anahtarı bilen kişiyi yeniden bulabilir. | Müşteri no yerine özet kod. **Hâlâ kişisel veridir.** |

## Veri işleme şartları

??? info "Açık rıza, istisnalar ve genel ilkeler"

    Kişisel veri kural olarak **açık rıza** ile işlenir. Kanun'un 5. maddesi, açık rıza olmadan işlemeye izin veren şartları sayar: kanunlarda açıkça öngörülmesi, fiilî imkânsızlık, **sözleşmenin kurulması veya ifası**, **hukuki yükümlülük**, kişinin veriyi alenileştirmesi, bir hakkın tesisi/kullanılması/korunması ve **meşru menfaat** (kişinin temel hak ve özgürlüklerine zarar vermemek kaydıyla).

    Tüm işlemlerde Kanun'un 4. maddesindeki **genel ilkeler** geçerlidir: hukuka ve dürüstlük kurallarına uygunluk, doğruluk ve güncellik, **belirli, açık ve meşru amaç**, amaçla bağlantılı, sınırlı ve **ölçülü** olma, gerekli süre kadar saklama.

## 2024 değişiklikleri: 7499 sayılı Kanun

7499 sayılı Kanun (Resmî Gazete, **12.03.2024**) ile KVKK'da önemli değişiklikler yapıldı. Değişiklikler **01.06.2024**'te yürürlüğe girdi.

??? info "Değişiklikler tablosu ve yönetmelik"

    | Konu | Önce | 2024 değişikliğinden sonra |
    |---|---|---|
    | **Özel nitelikli veri** (md. 6) | Sağlık ve cinsel hayat dışındakiler açık rıza veya kanunda öngörülme şartıyla; sağlık verisi sınırlı şartlarla | İşleme şartları genişletildi. Örneğin istihdam, iş sağlığı ve güvenliği, sosyal güvenlik yükümlülükleri ve kişinin alenileştirdiği veriler için ayrı şartlar tanımlandı. |
    | **Yurt dışına aktarım** (md. 9) | Ağırlıklı olarak açık rıza veya Kurul izni | Kademeli sistem: (1) **yeterlilik kararı**, (2) **uygun güvenceler**: standart sözleşme (imzadan sonra **5 iş günü** içinde Kurum'a bildirilir), bağlayıcı şirket kuralları, taahhütname ve Kurul izni, (3) arızi aktarımlar için sınırlı istisnalar |
    | **İdari para cezalarına itiraz** | Sulh ceza hâkimliği | **İdare mahkemeleri** |
    | **Geçiş** | | Eski açık rızaya dayalı aktarım hükmü 01.09.2024'e kadar uygulanabildi |

    Aktarım kurallarının ayrıntısı **Kişisel Verilerin Yurt Dışına Aktarılmasına İlişkin Usul ve Esaslar Hakkında Yönetmelik**'te (Resmî Gazete, 10.07.2024) düzenlenmiştir.

!!! info "Analist için anlamı: bulut ve yapay zekâ araçları"
    Yurt dışında barındırılan bir bulut hizmetine, analiz aracına veya yapay zekâ asistanına kişisel veri yüklemek **yurt dışına aktarım** sayılabilir. Bu nedenle kurumunuzun onayladığı ve gerekli sözleşmeleri yapılmış araçları kullanın ([BVA203](../dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md)).

## Veri güvenliği ve ihlal bildirimi

??? info "Güvenlik tedbirleri, ihlal bildirimi ve kişinin hakları"

    - Kanun'un 12. maddesi veri sorumlusuna **uygun güvenlik düzeyini sağlamak için teknik ve idari tedbirleri alma** yükümlülüğü getirir: erişim yetkilendirmesi, şifreleme, kayıt (log) tutma, eğitim, gizlilik taahhütleri.
    - Veriler yetkisiz kişilerce ele geçirilirse veri sorumlusu durumu en kısa sürede ilgili kişiye ve Kurul'a bildirir. Kurul bu süreyi **72 saat** olarak yorumlamaktadır.
    - Kişiler, Kanun'un 11. maddesi uyarınca verilerinin işlenip işlenmediğini öğrenme, düzeltilmesini ve silinmesini isteme gibi haklara sahiptir.

??? info "2026 idari para cezaları"

    Cezalar her yıl yeniden değerleme oranında artırılır. 2026 için oran **%25,49**'dur:

    | İhlal | Alt sınır (TL) | Üst sınır (TL) |
    |---|--:|--:|
    | Aydınlatma yükümlülüğü | 85.437 | 1.709.200 |
    | Veri güvenliği yükümlülükleri | 256.357 | 17.092.242 |
    | Kurul kararlarına uymama | 427.263 | 17.092.242 |
    | VERBİS kayıt ve bildirim | 341.809 | 17.092.242 |
    | Yurt dışı aktarımda standart sözleşme bildirimi | 90.308 | 1.806.377 |

## Üniversitelerin internette paylaşımı: 2026/1301 sayılı İlke Kararı

Kişisel Verileri Koruma Kurulu'nun 1 Temmuz 2026 tarihli ve 2026/1301 sayılı *Kamu Tüzel Kişiliğini Haiz Veri Sorumluları Tarafından Kişisel Verilerin İnternet Ortamında Paylaşılması Hakkında İlke Kararı*, 28 Temmuz 2026 tarihli ve 33323 sayılı Resmî Gazete'de yayımlandı. Karar; kamu kurumlarını, belediyeleri, il özel idarelerini ve **üniversiteleri** kapsar. Yalnızca resmî internet siteleri değil, kurumların **sosyal medya hesapları** da kapsamdadır.

??? info "Kararın temel mesajları"

    Kararın temel mesajları:

    - Kişisel veri içeren bir belgeyi internette yayımlamak da **kişisel veri işleme** faaliyetidir. Bu nedenle Kanun'un 5. maddesindeki (özel nitelikli veriler için 6. maddesindeki) işleme şartlarından birine dayanmalıdır.
    - Paylaşım **amaçla sınırlı ve ölçülü** olmalıdır. Amacın gerektirmediği kişisel veriler yayımlanmamalı, gerekli teknik ve idari tedbirler alınmalıdır.
    - Örneğin sınav ve mülakat sonuçları gibi listeler, kişileri gereksiz yere tanımlayacak biçimde toplu olarak yayımlanmamalıdır.

!!! tip "Öğrenciler, kulüpler ve analistler için pratik sonuç"
    Ders, kulüp veya proje sayfalarında öğrenci adı, numarası, fotoğrafı ve iletişim bilgisini **varsayılan olarak yayımlamayın**. Sonuçları toplulaştırılmış ve kişiyi tanımlamayan biçimde paylaşın. Kişisel bilgi gerekiyorsa kişinin bilgilendirilmiş açık rızasını yazılı olarak alın ve rızanın her kanal (web sitesi, sosyal medya, basılı materyal) için ayrı verildiğinden emin olun. GitHub gibi sürüm kontrollü ortamlarda bir dosyayı silmek onu geçmişten silmez. Bu nedenle kişisel veriyi **hiç commit etmemek** en güvenli yoldur.

## Üretken yapay zekâ ve kişisel veri

Kurum, **24 Kasım 2025**'te *Üretken Yapay Zekâ ve Kişisel Verilerin Korunması Rehberi (15 Soruda)* yayımladı. Rehber; üretken yapay zekânın yaşam döngüsünü ve risklerini, bu sistemlerdeki veri işlemenin KVKK karşısındaki durumunu ve bireysel kullanıcılar ile ebeveynler için önerileri ele alır.

??? tip "Analistler için pratik kurallar"

    Analistler için pratik kurallar:

    - [ ] Halka açık sohbet asistanlarına **müşteri, hasta veya çalışan verisi** yapıştırmayın.
    - [ ] Kurumsal bir yapay zekâ hizmeti kullanılıyorsa verilerin model eğitiminde kullanılıp kullanılmadığını ve nerede saklandığını öğrenin.
    - [ ] İstem ve örneklerde **sentetik veya anonimleştirilmiş** veri kullanın ([BVA118](../dersler/2-yariyil/bva118-uretken-yapay-zekalar.md)).
    - [ ] Modelin ürettiği kişiye ilişkin bilgileri doğrulamadan kullanmayın (uydurma/halüsinasyon riski).

## Uygulama: paylaşmadan önce takma ad ve k-anonimlik

!!! question "Görev"
    Bir pazarlama ajansı, müşteri bölütleme için müşteri tablosunu istiyor. Tabloyu paylaşmadan önce (1) müşteri numarasını takma ada çevirin, (2) yaş ve şehri genelleştirin, (3) her (bölge, yaş grubu, cinsiyet) birleşiminde **en az 5 kişi** olmasını sağlayın (*k-anonimlik*, k = 5).

??? example "Python kodunu göster"

    ```python
    --8<-- "ornekler/kvkk/takma_ad_ve_k_anonimlik.py"
    ```

**Çıktı:**

```text
Şehir + yaş grubu + cinsiyet : k =   1, 5'ten küçük gruplardaki kişi = 130
Bölge + yaş grubu + cinsiyet : k =   2, 5'ten küçük gruplardaki kişi = 19
Bastırmadan sonra           : k =   6, paylaşılan kayıt = 1828 / 1847
```

**Yorum:** Yalnızca şehir, yaş grubu ve cinsiyet bilinse bile **130 kişi** 5'ten küçük gruplarda yer alıyor. Yani bu kişiler başka bir bilgiyle kolayca tanınabilir. Şehri bölgeye genelleştirmek riski 19 kişiye indiriyor. Kalan küçük grupları bastırınca her grupta en az 6 kişi kalıyor ve kayıtların %99'u paylaşılabiliyor.

!!! warning "k-anonimlik tek başına yeterli değildir"
    k-anonimlik, gruptaki herkesin aynı hassas değere sahip olduğu durumlarda bilgi sızmasını önlemez. Bu nedenle l-çeşitlilik ve diferansiyel gizlilik (*differential privacy*) gibi yöntemler de kullanılır. Ayrıca takma adlı veri, anahtar elinizde olduğu sürece **kişisel veri olmaya devam eder** ve KVKK'ya tabidir.

## Analist için KVKK kontrol listesi

- [ ] **Amaç:** Bu analiz için hangi verilere *gerçekten* ihtiyacım var? (veri minimizasyonu)
- [ ] **Erişim:** Ham kişisel veriye yalnızca yetkili kişiler erişiyor mu?
- [ ] **Takma ad / toplulaştırma:** Kimlik bilgilerini analizden önce çıkardım mı?
- [ ] **Test verisi:** Geliştirme ve eğitimde gerçek veri yerine sentetik veri kullandım mı?
- [ ] **Paylaşım:** Rapor ve panolarda küçük grupları (ör. 5 kişiden az) gizledim mi?
- [ ] **Araçlar:** Kullandığım bulut ve yapay zekâ araçları kurumun onayından geçti mi?
- [ ] **Saklama:** İş bitince geçici dosyaları ve kopyaları sildim mi?

## AB Genel Veri Koruma Tüzüğü (GDPR)

Avrupa Birliği'ndeki kişilere hizmet veren Türk şirketleri **GDPR**'a (2016/679) da tabi olabilir. KVKK büyük ölçüde GDPR'ın öncülü olan 95/46/AT Direktifi'nden esinlenmiştir. 2024 değişiklikleri, özellikle yurt dışı aktarım ve özel nitelikli veri konularında KVKK'yı GDPR'a yaklaştırmıştır.

## Kaynaklar

??? quote "Kaynakları göster (10)"

    - 6698 sayılı Kişisel Verilerin Korunması Kanunu (Resmî Gazete, 07.04.2016). <https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6698&MevzuatTur=1&MevzuatTertip=5>
    - 7499 sayılı Ceza Muhakemesi Kanunu ile Bazı Kanunlarda Değişiklik Yapılmasına Dair Kanun (Resmî Gazete, 12.03.2024, 32487).
    - Kişisel Verilerin Yurt Dışına Aktarılmasına İlişkin Usul ve Esaslar Hakkında Yönetmelik (Resmî Gazete, 10.07.2024).
    - Kişisel Verileri Koruma Kurulu (2026). *Kamu Tüzel Kişiliğini Haiz Veri Sorumluları Tarafından Kişisel Verilerin İnternet Ortamında Paylaşılması Hakkında İlke Kararı* (2026/1301; Resmî Gazete, 28.07.2026, 33323). Kamuoyu duyurusu: <https://www.kvkk.gov.tr/Icerik/8835/kamu-tuzel-kisiligini-haiz-veri-sorumlulari-tarafindan-kisisel-verilerin-internet-ortaminda-paylasilmasi-hakkinda-kisisel-verileri-koruma-kurulunun-01-07-2026-tarihli-ve-2026-1301-sayili-ilke-kararina-iliskin-kamuoyu-duyurusu>
    - Kişisel Verileri Koruma Kurumu (2025). *Üretken Yapay Zekâ ve Kişisel Verilerin Korunması Rehberi (15 Soruda)*. <https://www.kvkk.gov.tr/Icerik/8547/uretken-yapay-zeka-ve-kisisel-verilerin-korunmasi-rehberi-15-soruda>
    - Kişisel Verileri Koruma Kurumu. *Rehberler* (anonimleştirme, veri güvenliği, aydınlatma). <https://www.kvkk.gov.tr/Icerik/2030/rehberler>
    - Cottgroup (2025). *Administrative fine amounts in KVKK for 2026*. <https://cottgroup.com/tr/mevzuat/item/administrative-fine-amounts-in-kvkk-for-2026>
    - Regulation (EU) 2016/679 (GDPR). <https://eur-lex.europa.eu/eli/reg/2016/679/oj>
    - Near, J. P. ve Abuah, C. (2021). *Programming Differential Privacy*. Ücretsiz: <https://programming-dp.com/>
    - European Data Protection Board (2025). *Guidelines 01/2025 on Pseudonymisation* (kamuoyu görüşüne açılan sürüm). <https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines_en>
