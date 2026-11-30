---
title: BVA201 Uygulamalı Veri Analizi
description: İş sorusundan öneriye uçtan uca analiz süreci, varsayımların belgelenmesi ve bulguların anlatılması; kârlılık vakası Excel, Python ve R ile.
---

# BVA201 · Uygulamalı Veri Analizi

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">3. yarıyıl · Zorunlu</span><span>4 AKTS</span><span>Excel · Python (pandas) · R (dplyr)</span></div>

- İş sorusundan öneriye uçtan uca analiz: soru, varsayım, analiz, anlatım.
- **Uygulama:** aynı kârlılık vakası Excel, Python ve R ile.
- Bulguyu yöneticiye kısa bir özetle anlat.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ3, PÇ8, PÇ13, PÇ14, PÇ15, PÇ16 · ardından PÇ4, PÇ5</p>
</div>

## Ders neyi öğretir?

Uygulamalı veri analizi, teknik becerilerin **karar üretmeye** dönüştüğü yerdir. İyi bir analiz şu altı adımı izler:

```mermaid
flowchart LR
    A["1. Soruyu netleştir<br/>Kim karar verecek?"] --> B["2. Veriyi ve<br/>varsayımları belgele"]
    B --> C["3. Temizle ve<br/>birleştir"]
    C --> D["4. Analiz et<br/>Karşılaştır, ayrıştır"]
    D --> E["5. Doğrula<br/>İkinci yöntemle kontrol"]
    E --> F["6. Anlat ve öner<br/>Ne yapmalıyız?"]
```

??? info "Analistin üç alışkanlığı"

    1. **"Ortalama müşteri" yoktur, ayrıştırın:** Toplam rakam sorunları gizler. Kategori, kanal, il, zaman gibi boyutlarda kırılım yapın.
    2. **Varsayımlarınızı yazın:** "Maliyeti nasıl hesapladım? İadeyi nasıl ele aldım?" Varsayımı değişen analizin sonucu da değişir. Okuyucunun bunu bilmesi gerekir.
    3. **"Ne olmuş yani?" sorusunu sorun:** Her bulgunun yanına bir **sonuç** ve bir **öneri** ekleyin. "Elektronik marjı %25" bir bulgudur; "Elektronik cironun %40'ını getiriyor ama kârın yalnızca %28'ini" bir içgörüdür.

??? info "Bulgu anlatımında piramit ilkesi"

    Yöneticiler önce **sonucu** duymak ister. Rapor, önce ana mesajı vermeli, ardından destekleyici bulgulara ve en sonda ayrıntılara inmelidir. **SCQA** kalıbı (Durum, Sorun, Soru, Yanıt; *Situation, Complication, Question, Answer*) bu yapıyı kurmayı kolaylaştırır.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Tipik vaka |
    |---|---|
    | Perakende / e-ticaret | Kategori kârlılığı, kampanya etkinliği, sepet analizi |
    | Bankacılık | Şube performansı, ürün kârlılığı, müşteri değeri |
    | Üretim | Fire ve kalite kaybı analizi, verimlilik |
    | Lojistik | Teslim süresi ve maliyet analizi, rota verimliliği |
    | Sağlık | Bölüm bazında maliyet ve hasta akışı |
    | Kamu | Bütçe gerçekleşme ve hizmet erişim analizi |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (10 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Brüt / net ciro | Gross / net revenue | İndirim ve iade öncesi / sonrası satış |
    | Brüt kâr / kâr marjı | Gross profit / margin | Ciro − maliyet / kârın ciroya oranı |
    | Kırılım | Breakdown / segmentation | Bir göstergeyi alt gruplara ayırma |
    | Temel performans göstergesi | KPI | İşin başarısını ölçen sayı |
    | Varsayım | Assumption | Analizde kabul edilen ve sonucu etkileyen koşul |
    | Duyarlılık analizi | Sensitivity analysis | Varsayım değişince sonucun nasıl değiştiği |
    | Karışım etkisi | Mix effect | Toplam değişimin, grupların payındaki değişimden gelmesi |
    | İçgörü | Insight | Karar için anlam taşıyan bulgu |
    | Yönetici özeti | Executive summary | Ana mesaj + öneri, tek sayfa |
    | Paydaş | Stakeholder | Analizden etkilenen veya karar veren kişi |

## Uygulama: aynı vaka, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva201_karlilik_analizi.ipynb) Python örneğini tarayıcıda çalıştırın: [`karlilik_analizi`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva201_karlilik_analizi.ipynb)

!!! question "Vaka: Kârlılık nerede eriyor?"
    Karadeniz Ticaret'in finans müdürü "Ciro büyüyor ama kâr aynı hızla büyümüyor gibi. 2025'te kârlılığı en çok hangi kategori ve kanal düşürüyor?" diye soruyor.

    **Varsayımlar** (raporda yazılmalı):

    - Maliyet = adet × birim fiyat × ürünün maliyet oranı. İndirim maliyeti değiştirmez, yalnızca ciroyu azaltır.
    - İade edilen siparişin cirosu tamamen geri ödenir ve ürün stoğa döner. Bu yüzden iade edilen satırda ciro da maliyet de sıfır sayılır.

    **İstenen:** kategori × kanal tablosunda net ciro, brüt kâr, kâr marjı, indirim payı ve iade oranı; marjı en düşük kombinasyonlar; yönetici özeti.

=== "Excel"

    Hazır dosya: [`ornekler/bva201/excel/karlilik_analizi.xlsx`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/raw/main/ornekler/bva201/excel/karlilik_analizi.xlsx) (2025 yılı, 11.440 satış satırı)

    **Veri sayfasındaki yardımcı sütunlar** (2. satır için):

    | Sütun | Formül | Türkçe Excel |
    |---|---|---|
    | I · brüt ciro | `=D2*E2` | aynı |
    | J · indirim TL | `=I2-F2` | aynı |
    | K · net ciro | `=IF(G2=0;F2;0)` | `=EĞER(G2=0;F2;0)` |
    | L · maliyet | `=IF(G2=0;I2*H2;0)` | `=EĞER(G2=0;I2*H2;0)` |
    | M · brüt kâr | `=K2-L2` | aynı |

    **Özet sayfası:** `=SUMIFS(Veri!K:K;Veri!B:B;$A2;Veri!C:C;$B2)` (Türkçe: `ÇOKETOPLA`) ile kategori × kanal tablosu kurulur. Marj sütununa kırmızı-yeşil renk skalası uygulanır. Aynı tablo **PivotTable + Hesaplanmış Alan** (*PivotTable Analizi > Alanlar, Öğeler ve Kümeler > Hesaplanmış Alan*: `Marj = brut_kar / net_ciro`) ile de kurulabilir.

    Formüller LibreOffice ile yeniden hesaplatılıp Python sonuçlarıyla karşılaştırıldı.

    ```python
    --8<-- "ornekler/bva201/excel/excel_dosyasi_olustur.py"
    ```

=== "Python (pandas)"

    ```python
    --8<-- "ornekler/bva201/python/karlilik_analizi.py"
    ```

=== "R (dplyr)"

    ```r
    --8<-- "ornekler/bva201/r/karlilik_analizi.R"
    ```

**Sonuçlar** (üç araç birebir aynı değerleri üretti)

2025 toplamı: **net ciro 13.946.021 TL · brüt kâr 5.105.714 TL · marj %36,6**

| Kategori | Kanal | Net ciro (TL) | Brüt kâr (TL) | Marj % | İndirim payı % | İade edilen satır % |
|---|---|---:|---:|---:|---:|---:|
| Elektronik | Web | 1.841.964 | 464.193 | 25,2 | 3,8 | 13,1 |
| Elektronik | Mobil | 2.482.197 | 630.081 | 25,4 | 3,5 | 12,6 |
| Elektronik | Pazaryeri | 1.311.744 | 334.872 | 25,5 | 3,3 | 14,6 |
| Gıda | Mobil | 627.487 | 250.102 | 39,9 | 3,6 | 7,3 |
| Gıda | Web | 323.382 | 128.977 | 39,9 | 3,5 | 7,6 |

Kategori bazında marj: Elektronik %25,4 · Gıda %40,0 · Spor & Outdoor %41,8 · Ev & Yaşam %43,1 · Kitap & Kırtasiye %48,0 · Giyim %50,2.

!!! success "Yönetici özeti (örnek)"
    **Ana mesaj:** Kârlılığı düşüren asıl etken kanal değil, **ürün karmasıdır**. Elektronik, net cironun **%40'ını** getirirken brüt kârın yalnızca **%28'ini** üretiyor. Marjı her kanalda %25 civarında.

    **Destekleyici bulgular:**

    1. Elektronikte üç kanal arasındaki marj farkı yarım puanın altında. Kanal stratejisini değiştirmek kârlılığı belirgin biçimde artırmaz.
    2. Giyim en yüksek marjlı kategori (%50), ama iade oranı en yüksek kategorilerden biri. İadeyi azaltmak doğrudan kâr demektir.
    3. İndirimler cironun yaklaşık %3–4'ü düzeyinde. Kasım kampanyası dışında indirimin kârlılık üzerindeki etkisi sınırlı.

    **Öneriler:** (1) Elektronikte yüksek marjlı aksesuarlarla çapraz satış (sepete ekleme önerileri). (2) Giyimde beden rehberi ve ürün videolarıyla iade oranını düşürme pilotu. (3) Kategori bazında marj hedefinin aylık panoya eklenmesi ([BVA209](bva209-veri-gorsellestirme.md)).

    **Sınırlılıklar:** Kargo, pazaryeri komisyonu ve pazarlama giderleri hesaba katılmadı. Pazaryeri komisyonu eklendiğinde Pazaryeri kanalının marjı düşecektir. Bu analiz bir sonraki adım olarak önerilir.

!!! tip "Kendiniz deneyin: duyarlılık analizi"
    1. Pazaryeri satışlarına %15 komisyon ekleyin. Hangi kombinasyonlar en alta iner?
    2. İade edilen ürünlerin %30'unun satılamaz hâle geldiğini (maliyetin kaybedildiğini) varsayın. Giyimin marjı ne olur?
    3. 2024 ile 2025'i karşılaştırın. Toplam marjdaki değişimin ne kadarı kategori karmasından, ne kadarı kategori içi marj değişiminden geliyor? (Karışım etkisi)

??? info "Neden bu üç araç?"

    Uygulamalı analiz çoğu zaman bir ekipte **farklı araçlarla** yürür. Finans ekibi Excel kullanır, veri ekibi Python veya R ile çalışır. Aynı sonucu üç araçta üretmek hem çapraz doğrulama sağlar hem de ekipler arası iletişimi kolaylaştırır.

    - **Excel:** Paydaşların doğrudan açıp inceleyebileceği, formülü görünen, şeffaf model.
    - **Python (pandas):** Tekrarlanan analizleri otomatikleştirmek ve büyük veriye ölçeklemek için.
    - **R (dplyr):** Okunaklı veri dönüştürme dili ve güçlü istatistik/görselleştirme ekosistemi.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Analist + yapay zekâ ikilisi:** Dil modelleri kodu ve ilk taslağı hızla üretiyor. Analistin değeri, **doğru soruyu sormak, varsayımları sorgulamak ve sonucu doğrulamakta** yoğunlaşıyor.
    - **Not defterinden rapora:** Quarto ve Jupyter ile kod, tablo, grafik ve metin aynı belgede birleşiyor. Rapor her veri güncellemesinde yeniden üretilebiliyor.
    - **Anlamsal katman ve metrik tanımları:** "Net ciro" gibi metriklerin şirket genelinde tek tanımla hesaplanması için dbt, Power BI anlamsal modelleri ve metrik katmanları yaygınlaşıyor.
    - **Karar zekâsı:** Analizin yalnızca "ne oldu?" değil, "hangi kararın ne getireceği" sorusuna odaklanması (senaryo ve duyarlılık analizleri) öne çıkıyor.

## Kariyer araçları

### Kopya kağıdı: analiz raporu şablonu

```text
1. Başlık = Ana mesaj   (ör. "Elektronik ciroyu taşıyor, kârı değil")
2. Yönetici özeti        (3 cümle: durum, bulgu, öneri)
3. Soru ve kapsam        (hangi dönem, hangi veri, kim için)
4. Varsayımlar           (madde madde)
5. Bulgular              (her biri: grafik + 1 cümle yorum)
6. Öneriler              (sorumlu, süre, beklenen etki)
7. Sınırlılıklar         (neyi bilmiyoruz?)
8. Ek: Yöntem ve kod     (yeniden üretmek için)
```

??? question "Mülakat soruları"

    ??? question "Bir yönetici 'satışlar düştü, neden?' diye sorarsa nasıl başlarsınız?"
        Önce soruyu netleştiririm: Hangi dönem, hangi metrik (adet mi ciro mu), neye göre düşüş? Sonra veriyi kırılımlara ayırırım: kategori, kanal, il, müşteri tipi. Düşüşün tek bir yerden mi geldiğini, yoksa genel mi olduğunu bulurum. Dış etkenleri (mevsimsellik, kampanya, fiyat değişikliği) kontrol eder ve en olası açıklamayı verilerle destekleyerek sunarım.

    ??? question "Simpson paradoksu nedir? Bir örnek verin."
        Gruplar ayrı ayrı incelendiğinde görülen eğilimin, gruplar birleştirildiğinde tersine dönmesidir. Örneğin her kategoride marj artarken, düşük marjlı kategorinin payı büyüdüğü için toplam marj düşebilir. Bu yüzden toplam rakamlar her zaman kırılımlarla birlikte incelenmelidir.

    ??? question "Analizinizin doğru olduğundan nasıl emin olursunuz?"
        Toplamları bilinen bir kaynakla (muhasebe, ERP raporu) karşılaştırırım. Kritik hesapları ikinci bir yöntem veya araçla tekrar yaparım. Bu sayfada aynı sonucun üç araçta üretilmesi buna örnektir. Varsayımları açıkça yazar ve bir meslektaşımdan gözden geçirmesini isterim.

??? note "Portfolyo projesi önerisi"

    > **"Uçtan Uca Vaka Çalışması":** Açık bir veri seti seçin (ör. İBB Açık Veri, TÜİK). Bir iş sorusu tanımlayın, varsayımları yazın, analizi Python veya R ile yapıp Excel'de doğrulayın ve yukarıdaki şablonla 2 sayfalık bir rapor hazırlayın. GitHub reposunda raporu, kodu ve veriyi birlikte paylaşın. Bu tür çalışmalar işverenlerin en çok önemsediği portfolyo ögesidir.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (8)"

    **Akademik ve ders kitapları**

    - Wickham, H., Çetinkaya-Rundel, M. ve Grolemund, G. (2023). *R for Data Science* (2. baskı). O'Reilly. Ücretsiz: <https://r4ds.hadley.nz/>
    - McKinney, W. (2022). *Python for Data Analysis* (3. baskı). O'Reilly. Ücretsiz: <https://wesmckinney.com/book/>
    - Wickham, H. ve diğ. (2019). Welcome to the Tidyverse. *Journal of Open Source Software, 4*(43), 1686. <https://doi.org/10.21105/joss.01686>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - Microsoft. *PivotTable'da hesaplanmış alan oluşturma*. <https://support.microsoft.com/en-us/office/calculate-values-in-a-pivottable-11f41417-da80-435c-a5c6-b0185e59da77>
    - Posit. *Quarto belgeleri*. <https://quarto.org/docs/guide/>
    - pandas. *Group by: split-apply-combine*. <https://pandas.pydata.org/docs/user_guide/groupby.html>

    **Uygulayıcı deneyimi**

    - Knaflic, C. N. (2019). *Storytelling with Data: Let's Practice!* Wiley.
    - Berinato, S. (2016). *Good Charts: The HBR Guide to Making Smarter, More Persuasive Data Visualizations*. Harvard Business Review Press.
