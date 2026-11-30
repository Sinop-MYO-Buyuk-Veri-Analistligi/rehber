---
title: Portfolyo ve GitHub
description: İşverenin dikkatini çeken veri portfolyosu; GitHub profili, proje fikirleri, README şablonu, Tableau Public ve Kaggle profilleri, KVKK açısından dikkat edilecekler.
---

# Portfolyo ve GitHub

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Az ama iyi proje</span><span>README şablonu</span><span>KVKK'ya dikkat</span></div>

- Portfolyo, *"bunu yapabilirim"* cümlesinin kanıtıdır. İşverenler çoğu zaman yalnızca birkaç dakika ayırır; az sayıda ama iyi anlatılmış proje, çok sayıda yarım projeden etkilidir.
- İyi bir projenin beş öğesi: iş sorusu, veri, yöntem, sonuç, öneri ve sınırlılıklar.
- Gerçek kişisel veriyi ve şirket verisini asla yayımlamayın; aynı işi sentetik veriyle yeniden kurun.
</div>

## İyi bir veri projesinin beş öğesi

1. **İş sorusu:** "Kârlılığı en çok hangi kategori düşürüyor?" gibi tek cümlelik, net bir soru.
2. **Veri:** Kaynağı, boyutu, lisansı ve temizleme adımları.
3. **Yöntem:** Neden bu yöntemi seçtiğiniz. Alternatifleri de kısaca belirtin.
4. **Sonuç:** Bir grafik ve 2–3 cümlelik bulgu. Rakamla konuşun.
5. **Öneri ve sınırlılıklar:** Bulgu iş açısından ne anlama geliyor? Hangi varsayımlar sonucu değiştirebilir?

## Bu rehberden çıkabilecek portfolyo projeleri

??? example "Sekiz proje önerisi"

    | Proje | Dersler | Gösterdiği beceri |
    |---|---|---|
    | Kârlılık vakası ve yönetici özeti | [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) | İş sorusunu analize dönüştürme, anlatım |
    | Satış panosu (Power BI veya Tableau Public) | [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) | KPI tasarımı, görselleştirme |
    | Müşteri kaybı modeli ve özellik mühendisliği | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md) | Modelleme, değerlendirme, veri sızıntısından kaçınma |
    | Müşteri bölütleme (RFM) | [BVA102](../dersler/2-yariyil/bva102-veri-madenciligi.md) | Kümeleme, pazarlama önerisi |
    | Satış tahmini ve bütçe | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md) | Zaman serisi, tahmin hatasını raporlama |
    | Türkçe yorumlarda duygu analizi | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md) | NLP, model karşılaştırma |
    | SQL ile e-ticaret analizi | [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md) | Şema tasarımı, pencere fonksiyonları |
    | Fatura okuma hattı (OCR) | [BVA219](../dersler/3-yariyil/bva219-yapay-zeka-teknolojileri.md) | Otomasyon, insan kontrolü tasarımı |

!!! tip "Rehber projesini kendinize ait hâle getirin"
    Rehberdeki örneği aynen kopyalamak yerine **bir şeyi değiştirin**: farklı bir açık veri seti kullanın ([Açık Veri Setleri](../kaynaklar/acik-veri-setleri.md)), yeni bir soru sorun veya yöntemi geliştirin. Örneğin İBB Açık Veri Portalı'ndaki toplu taşıma verisiyle aylık yolcu tahmini yapabilirsiniz. Rehberden yararlandığınızı README'de belirtin.

## GitHub profilinizi hazırlamak

??? tip "GitHub profil kontrol listesi (7 madde)"

    - [ ] **Profil README'si:** Kullanıcı adınızla aynı adda bir depo açın (`kullaniciadi/kullaniciadi`). İçine 3–4 satırlık bir tanıtım ve öne çıkan projelerinizi yazın.
    - [ ] **Sabitlenmiş (pinned) depolar:** En iyi 4–6 projenizi profilin en üstüne sabitleyin.
    - [ ] **Açıklayıcı depo adları:** `proje1` yerine `musteri-kaybi-tahmini`.
    - [ ] Her depoda bir **README**, bir **LICENSE** ve gerekiyorsa `requirements.txt` bulunsun.
    - [ ] **Anlamlı commit mesajları:** *"Add RFM features"*, *"Fix date parsing"*.
    - [ ] Büyük veri dosyalarını depoya koymayın. Üretici betik veya indirme bağlantısı verin.
    - [ ] Projeyi **GitHub Pages** ile web sayfası olarak yayımlamayı düşünün. Bu rehberin kendisi de böyle yayımlanır.

## README şablonu

??? example "README şablonunu göster"

    ```markdown
    # Müşteri Kaybı Tahmini (Customer Churn Prediction)

    **Soru:** Hangi müşteriler önümüzdeki 3 ayda alışverişi bırakacak?

    ## Veri
    - Kaynak: Karadeniz Ticaret sentetik veri seti (970 müşteri, 2024–2025)
    - Hedef değişken: 2026'nın ilk çeyreğinde sipariş yok = kayıp (%38,6)

    ## Yöntem
    1. Ham sipariş verisinden RFM ve davranış özellikleri ürettim (SQL + pandas).
    2. Lojistik regresyon modeli kurdum; %70 eğitim / %30 test.
    3. Başarıyı AUC ve karışıklık matrisiyle ölçtüm.

    ## Sonuçlar
    - Test AUC: 0,75
    - En güçlü sinyal: son siparişten bu yana geçen gün sayısı (recency)
    - Öneri: 60 günü aşan müşterilere hatırlatma kampanyası

    ![ROC eğrisi](grafikler/roc.png)

    ## Nasıl çalıştırılır?
    pip install -r requirements.txt
    python kayip_modeli.py

    ## Sınırlılıklar
    Veri sentetiktir; gerçek davranışı birebir yansıtmaz.
    ```

## Diğer profiller

??? info "LinkedIn, Tableau Public, Kaggle, blog"

    | Platform | Ne için? |
    |---|---|
    | **LinkedIn** | Projelerinizi kısa yazılarla paylaşın. "Öne çıkanlar" bölümüne portfolyo bağlantınızı ekleyin. |
    | **Tableau Public** | Panolarınız herkese açık ve etkileşimli olarak yayımlanır. Herkese açık olduğu için yalnızca açık veya sentetik veri kullanın. |
    | **Kaggle** | Not defterleri ve yarışmalar. Sıralamadan çok, iyi anlatılmış not defterleri dikkat çeker. |
    | **Kişisel blog** (Medium, GitHub Pages) | Bir projeyi baştan sona anlatan yazı, mülakatta konuşacağınız hikâyeyi hazırlar. |

## KVKK ve gizlilik: dikkat edilmesi gerekenler

!!! danger "Gerçek kişisel veriyi asla yayımlamayın"
    - İşletmede mesleki eğitim veya iş yerinde eriştiğiniz **şirket verisini** izin almadan portfolyoya koymayın. Gizlilik sözleşmesi imzaladıysanız bu yasaktır.
    - Gerçek müşteri adları, telefonlar, T.C. kimlik numaraları veya sağlık bilgileri içeren dosyaları hiçbir koşulda paylaşmayın ([KVKK](../hukuk-ve-etik/kvkk.md)).
    - İş yerindeki çalışmanızı anlatmak için **sentetik veriyle** benzer bir proje kurun ve "gerçek proje şirket verisiyle yapıldı, burada sentetik veriyle yeniden üretildi" notunu ekleyin.
    - API anahtarlarını ve şifreleri koda yazmayın. Ortam değişkeni veya `.env` dosyası kullanın ve `.env`'yi `.gitignore`'a ekleyin.

## Kaynaklar

??? quote "Kaynakları göster (5)"

    - GitHub Docs. *Managing your profile README*. <https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme>
    - GitHub Docs. *About GitHub Pages*. <https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages>
    - Wilson, G. ve diğ. (2017). Good enough practices in scientific computing. *PLOS Computational Biology*, 13(6), e1005510. <https://doi.org/10.1371/journal.pcbi.1005510>
    - The Turing Way Community (2022). *The Turing Way: A handbook for reproducible, ethical and collaborative research*. <https://book.the-turing-way.org/>
    - Robinson, E. ve Nolis, J. (2020). *Build a Career in Data Science*. Manning.
