---
title: Başlarken
description: Rehberi kimin için, nasıl kullanacağınız; hedef mesleğe göre öğrenme yolları ve depo yapısı.
---

# Başlarken

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Buradan başla</span><span>Kurulumsuz: Colab</span><span>Mesleğe göre yollar</span></div>

- Rehberi baştan sona okumak gerekmez: ders sırasıyla ya da hedef mesleğe göre ilerleyin.
- Kurulum istemiyorsanız Colab defterleri veriyle birlikte açılır; kendi bilgisayarınızda komutları depo kök klasöründen çalıştırın.
- Bir hata ya da eskimiş bilgi görürseniz **Issues**'tan bildirin, düzeltmenizi **Pull Request** ile önerin.
</div>

<div class="grid cards kartlar" markdown>

-   :material-download-outline: **[Kurulum](kurulum.md)**

    Python, R, Git ve diğer araçlar; sık hatalar

-   :material-database-outline: **[Ortak veri seti](ortak-veri-seti.md)**

    Karadeniz Ticaret: derslerin ortak verisi

-   :material-lightning-bolt: **[Kısa yollar](../kisa-yollar.md)**

    Sık yapılan 10 iş, dört araçta

-   :material-book-open-variant: **[Ders listesi](../dersler/index.md)**

    24 ders, yarıyıllara göre

</div>

## Bu rehber kimin için?

<div class="serit">
<div><b>Büyük Veri Analistliği öğrencileri ve mezunları</b><span>Derste öğrendiğinizi iş hayatındaki araçlara aktarmak, mülakata hazırlanmak ve portfolyo oluşturmak için.</span></div>
<div><b>Öğretim elemanları</b><span>Derslerde kullanılabilecek, test edilmiş ve açık lisanslı uygulama örnekleri için.</span></div>
<div><b>Alana geçiş yapmak isteyenler</b><span>Veri analistliğine sıfırdan, sıralı ve uygulamalı bir yol arıyorsanız.</span></div>
</div>

## Rehberi nasıl kullanmalı?

Rehberi baştan sona okumanız gerekmez. İki yol önerilir:

1. **Ders sırasıyla:** Bir dersi alırken o dersin sayfasını ve uygulamasını izleyin. [Ders listesi](../dersler/index.md) dersler arasındaki bağlantıları da gösterir.
2. **Hedef mesleğe göre:** Aşağıdaki yollardan birini seçin. Her yol, ilgili derslerin sayfalarını iş hayatında en çok gerekecek sırayla dizer.

### Mesleğe göre öğrenme yolları

Program bilgi paketinde mezunlar için öngörülen meslekler: **veri analisti, iş zekâsı uzmanı, raporlama uzmanı, veri yöneticisi ve veri tabanı sorumlusu**. Meslek tanımları ve iş ilanlarında aranan beceriler için [Sektör Rehberi](../kariyer/sektor-rehberi.md) sayfasına bakın.

=== "Veri analisti"

    1. [BVA113](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md) Excel ile rapor → 2. [BVA103](../dersler/1-yariyil/bva103-veri-bilimi.md) veri temizleme → 3. [BVA107](../dersler/1-yariyil/bva107-istatistik-ve-olasilik.md) hipotez testi → 4. [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md) SQL → 5. [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) vaka analizi → 6. [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) pano

    **Portfolyo:** BVA201 kârlılık vakası + BVA209 panosu.

=== "İş zekâsı / raporlama uzmanı"

    1. [BVA113](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md) → 2. [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md) → 3. [BVA103](../dersler/1-yariyil/bva103-veri-bilimi.md) (Power Query) → 4. [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) (Power BI, DAX) → 5. [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md) tahmin → 6. [BVA229](../dersler/3-yariyil/bva229-proje-yonetimi-ve-uygulamalari.md)

    **Sertifika önerisi:** Microsoft PL-300 ([Sertifikalar](../kariyer/sertifikalar.md)).

=== "Veri tabanı sorumlusu / veri yöneticisi"

    1. [BVA101](../dersler/1-yariyil/bva101-programlama-temelleri.md) → 2. [BVA105](../dersler/1-yariyil/bva105-veri-yapilari-ve-algoritmalar.md) → 3. [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md) → 4. [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md) → 5. [BVA203](../dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md) → 6. [KVKK](../hukuk-ve-etik/kvkk.md)

    **Portfolyo:** BVA112 şeması + BVA106/BVA203 veri gölü sorgusu.

=== "Makine öğrenmesi / yapay zekâ yönü"

    1. [BVA101](../dersler/1-yariyil/bva101-programlama-temelleri.md) → 2. [BVA109](../dersler/1-yariyil/bva109-matematik.md) → 3. [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md) → 4. [BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md) → 5. [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md) → 6. [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md) ve [BVA118](../dersler/2-yariyil/bva118-uretken-yapay-zekalar.md)

    **Not:** Bu yön, ön lisans sonrası [DGS ile lisans](../kariyer/index.md#egitime-devam) veya ek eğitimle daha da güçlenir.

## Uygulamaları nasıl çalıştırırım?

| Yol | Ne gerekir? | Ne zaman uygun? |
|---|---|---|
| **Google Colab** | Yalnızca Google hesabı | Python örneklerine hızlı başlamak için. `notebooks/` klasöründeki defterler doğrudan açılır. |
| **Kendi bilgisayarınız** | Python, isteğe bağlı R, Java ve veritabanları | Tüm örnekler ve gerçek iş ortamına benzer bir kurulum için. Bkz. [Kurulum](kurulum.md). |
| **Grafik arayüzlü araçlar** | Excel, SPSS, Power BI, Tableau, KNIME, Gephi vb. | Sayfadaki adım adım yönergeleri izleyin. Hazır çalışma kitapları depoda bulunur. |

!!! tip "Komutları depo kök klasöründen çalıştırın"
    Tüm örnekler veri dosyalarına `ornekler/veri/...` gibi **göreli yollarla** erişir. Bu nedenle komutları her zaman deponun kök klasöründen (`rehber/`) çalıştırın.

## Depo yapısı

??? info "Klasör ağacını göster"

    ```text
    rehber/
    ├── docs/                  # Bu web sitesinin sayfaları (Markdown)
    │   ├── dersler/           # 24 ders sayfası (1-yariyil/, 2-yariyil/, 3-yariyil/)
    │   ├── kariyer/           # Meslekler, sertifikalar, mülakat, portfolyo, İME
    │   ├── hukuk-ve-etik/     # KVKK, AB Yapay Zekâ Yasası, etik
    │   └── kaynaklar/         # Açık veri, araç seçimi, kaynakça, sözlük
    ├── ornekler/              # Test edilmiş kod örnekleri (ders koduna göre)
    │   ├── veri/              # Ortak veri seti ve üretici program
    │   ├── bva101/ … yd101/   # Her dersin üç araçla çözümü
    ├── notebooks/             # Google Colab defterleri (Python örneklerinden üretilir)
    ├── scripts/               # Test, doğrulama ve depo ayar programları
    ├── mkdocs.yml             # Site ayarları
    └── requirements*.txt      # Gerekli Python paketleri
    ```

## Sayfalardaki kutular

??? info "Kutu türlerini göster"

    !!! tip "İpucu"
        İşinizi kolaylaştıracak pratik bilgi.

    !!! warning "Dikkat"
        Sık yapılan hata veya yanlış anlama.

    !!! info "Bilgi"
        Arka plan, tanım veya kaynak notu.

    !!! question "Problem / Görev"
        Uygulama bölümünde çözülecek iş problemi.

## Hata bildirme ve katkı

Bir hata, güncelliğini yitirmiş bilgi veya kırık bağlantı fark ederseniz deponun **Issues** bölümünden bildirebilirsiniz. Her sayfanın sağ üstündeki kalem simgesi o sayfanın kaynağını açar. Düzeltmenizi **Pull Request** olarak önerebilirsiniz. Katkı yapmak, GitHub portfolyonuz için de iyi bir başlangıçtır ([Portfolyo ve GitHub](../kariyer/portfolyo.md)).
