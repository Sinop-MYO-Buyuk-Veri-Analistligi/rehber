---
title: Açık Veri Setleri
description: Açık veri kaynakları (portallar ve depolar) ile dünyada ve Türkiye'de yaygın kullanılan veri setleri; akademik künye, lisans, yaygınlık göstergesi ve sınırlılıklar.
---

# Açık Veri Setleri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">Kaynak ≠ veri seti</span><span>15 kaynak · 29 veri seti</span><span>Aralık 2026</span></div>

- **Açık veri kaynağı** veri setlerini barındıran ve dağıtan platformdur; **veri seti** belirli bir amaçla derlenmiş, sınırları belli bir veri koleksiyonudur. Örneğin Kaggle Datasets bir kaynak, Titanic bir veri setidir.
- Kaynaklar Türkiye ve dünya olarak; yaygın veri setleri tablo, görüntü, metin, zaman serisi ve büyük veri ile Türkiye başlıklarında listelenir.
- Her veri setinin akademik künyesi açılır kutudadır: hazırlayan, yıl, boyut, görev, lisans, erişim, yaygınlık göstergesi, sınırlılıklar, ilgili ders ve APA 7 atfı.
</div>

## Kavramlar: kaynak, veri seti, kıyaslama seti

| | Açık veri kaynağı | Veri seti |
|---|---|---|
| **Tanım** | Veri setlerini barındıran, aranabilir kılan ve dağıtan platform (portal, depo) | Belirli bir amaçla derlenmiş; sürümü, kapsamı ve sınırları belli veri koleksiyonu |
| **Örnek** | Kaggle Datasets, UCI ML Repository, TÜİK Veri Portalı | Titanic, Iris, Tüketici Fiyat Endeksi serisi |
| **Atıfta ne yazılır?** | Platformun adı, bağlantısı ve erişim tarihi | Hazırlayan, yıl, sürüm ve kalıcı tanımlayıcı (DOI) |

**Kıyaslama (benchmark) veri seti**, yöntemleri aynı koşullarda karşılaştırmak için ortak kullanılan veri setidir; MNIST, ImageNet ve SQuAD bu türdendir. Koch ve diğ. (2021), makine öğrenmesi araştırmalarında kullanımın giderek daha az sayıda kıyaslama setinde toplandığını göstermiştir: bir setin yaygın olması onu her soru için uygun kılmaz. Bu sayfadaki künye yapısı, veri setlerinin nasıl ve neden oluşturulduğunu belgelemeyi öneren *veri kartı* (datasheet) yaklaşımına dayanır (Gebru ve diğ., 2021).

## Açık veri kaynakları

Aşağıdaki platformlar tek bir veri seti değil, çok sayıda veri setine erişim sağlar.

### Türkiye

<div class="grid cards kartlar" markdown>

-   **[TÜİK Veri Portalı](https://data.tuik.gov.tr/)**

    Nüfus, işgücü, enflasyon, turizm, bilişim kullanımı ve yüzlerce resmî istatistik

    BVA107 · BVA108 · BVA201 · BVA209

-   **[TCMB Elektronik Veri Dağıtım Sistemi (EVDS)](https://www.tcmb.gov.tr/)**

    Döviz kurları, faiz, fiyat endeksleri, ödemeler dengesi; zaman serileri ve API

    BVA108 · BVA109

-   **[EPİAŞ Şeffaflık Platformu](https://seffaflik.epias.com.tr/)**

    Saatlik elektrik tüketimi, üretim ve piyasa fiyatları

    BVA106 · BVA108 (enerji sektörü)

-   **[İBB Açık Veri Portalı](https://data.ibb.gov.tr/)**

    İstanbul'da toplu taşıma, trafik, su, otopark ve hava kalitesi verileri

    BVA106 · BVA108 · BVA209

-   **[İzmir Büyükşehir Açık Veri](https://acikveri.bizizmir.com/)**

    Ulaşım, çevre, kültür ve kent hizmetleri

    BVA201 · BVA209

-   **[ÖSYM ve YÖK Atlas](https://yokatlas.yok.gov.tr/)**

    Yükseköğretim programlarının kontenjan, yerleşme ve puan bilgileri

    BVA107 · BVA201

-   **[OpenStreetMap Türkiye](https://download.geofabrik.de/europe/turkey.html)**

    Yol, bina, işletme ve noktasal coğrafi veriler

    BVA105 (graf) · BVA106

</div>

### Dünya

<div class="grid cards kartlar" markdown>

-   **[Kaggle Datasets](https://www.kaggle.com/datasets)**

    Her alandan topluluk veri setleri ve örnek not defterleri

    Hepsi

-   **[UCI Machine Learning Repository](https://archive.ics.uci.edu/)**

    Klasik makine öğrenmesi veri setleri. Örneğin *Online Retail II* (e-ticaret, sepet analizi)

    BVA102 · BVA104

-   **[Hugging Face Datasets](https://huggingface.co/datasets)**

    Türkçe dahil metin, ses ve görüntü veri setleri

    BVA110 · BVA118 · BVA213

-   **[Dünya Bankası Açık Veri](https://data.worldbank.org/)**

    Ülke bazında ekonomi, eğitim, sağlık ve çevre göstergeleri

    BVA107 · BVA209

-   **[OECD Data Explorer](https://data-explorer.oecd.org/)**

    OECD ülkelerinin karşılaştırmalı istatistikleri

    BVA201 · BVA209

-   **[Eurostat](https://ec.europa.eu/eurostat)**

    Avrupa istatistikleri; Türkiye için de birçok gösterge

    BVA108 · BVA209

-   **[Our World in Data](https://ourworldindata.org/)**

    Enerji, sağlık, iklim ve teknoloji üzerine düzenlenmiş veri ve grafikler

    BVA119 · BVA209

-   **[Google Dataset Search](https://datasetsearch.research.google.com/)**

    Web'deki veri setlerini arama motoru

    Hepsi

</div>

## Yaygın kullanılan veri setleri

Bu bölümde veri analistlerinin, veri bilimcilerin ve veri mühendislerinin çoğunun tanıdığı veri setleri yer alır. Seçimde iki ölçüt kullanıldı: setin alanında kıyaslama ya da öğretim verisi olarak yerleşmiş olması ve yaygınlığının doğrulanabilir bir göstergesinin bulunması.

??? info "Yaygınlık nasıl gösterildi?"

    - **İndirme sayısı:** Resmî ya da yaygın kullanılan Hugging Face kopyasının son 30 günlük indirme sayısı, 2 Aralık 2026 tarihinde okunmuştur. Sayı yalnızca o platformdaki kullanımı yansıtır; aynı set kütüphaneler ve özgün siteler üzerinden de indirildiği için gerçek kullanım daha yüksektir.
    - **Kütüphaneye yerleşik olma:** Setin scikit-learn, R, Keras, torchvision ya da TensorFlow Datasets gibi standart kütüphanelerle birlikte gelmesi, öğretimde ve uygulamada yerleşik olduğunu gösterir.
    - **Kaynakla gösterilen kullanım:** Setin önemli bir çalışmada ya da modelde kullanıldığı hakemli bir kaynakla belgelenir.
    - **Türkiye'deki kamu verileri:** Kurumlar kullanım sayısı yayımlamadığından dayanak, kurumun ilgili alandaki resmî veri sağlayıcısı olmasıdır.

??? note "Atıf ve kaynak kuralı"

    Künyelerdeki atıf, veri setini yayımlayanın önerdiği biçime ve kalıcı tanımlayıcısına göre verilir; klasik setlerde yıl, setin özgün yılıdır. Yaygınlık, lisans ve sınırlılık bilgilerinin dayanağı 2016–2026 kaynaklarıdır ve sayfanın sonundaki **Kaynaklar** bölümünde listelenir.

### Tablo verisi

??? abstract "Iris · 150 çiçek, 4 ölçüm · sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Ölçümler: Edgar Anderson; yayımlayan: R. A. Fisher, 1936 |
    | **Boyut** | 150 çiçek × 4 ölçüm (çanak ve taç yaprağın boyu ve eni, cm); 3 tür, her türden 50 |
    | **Görev** | Çok sınıflı sınıflandırma; kümeleme ve görselleştirme alıştırmaları |
    | **Lisans** | CC BY 4.0 (UCI) |
    | **Erişim** | [UCI ML Repository](https://archive.ics.uci.edu/dataset/53/iris) · scikit-learn `load_iris()` · R `iris` |
    | **Yaygınlık** | scikit-learn ve R'ye yerleşik; scikit-learn'ün Hugging Face kopyası: son 30 günde 17.063 indirme (2 Aralık 2026) |
    | **Sınırlılıklar** | Çok küçük ve kolay; gerçek bir sınıflandırma probleminin zorluğunu yansıtmaz. UCI sürümünde iki gözlem Fisher'ın makalesindekinden farklıdır (düzeltilmiş dosya: `bezdekIris.data`). Verinin kaynağı Unwin ve Kleinman (2021) tarafından yeniden incelenmiştir; güncel bir alternatif olarak Palmer Penguins önerilmektedir (Horst ve diğ., 2022). |
    | **İlgili ders** | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA107](../dersler/1-yariyil/bva107-istatistik-ve-olasilik.md), [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) |
    | **Atıf (APA 7)** | Fisher, R. A. (1936). *Iris* [Veri seti]. UCI Machine Learning Repository. <https://doi.org/10.24432/C56C76> |

??? abstract "Titanic · 891 + 418 yolcu · ikili sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Kaggle, 2012 (başlangıç yarışması); RMS Titanic yolcu listesine dayanır |
    | **Boyut** | Eğitim 891, test 418 yolcu; 12 sütun (bilet sınıfı, cinsiyet, yaş, ücret, biniş limanı…); test etiketleri gizli |
    | **Görev** | İkili sınıflandırma (hayatta kalma); eksik veri ve özellik mühendisliği alıştırması |
    | **Lisans** | Kaggle yarışma kurallarına tabi |
    | **Erişim** | [Kaggle](https://www.kaggle.com/competitions/titanic) · seaborn `load_dataset("titanic")` (891 satırlık işlenmiş sürüm) |
    | **Yaygınlık** | Kaggle'ın 28 Eylül 2012'den beri açık başlangıç yarışması; seaborn'a yerleşik. Kaggle katılımcı sayısını herkese açık metin olarak vermediği için sayısal gösterge eklenemedi. |
    | **Sınırlılıklar** | Küçük örneklem; yaş ve kabin sütunlarında çok sayıda eksik değer. Yolcu listesi tarihsel olarak kamuya açık olduğundan liderlik tablosundaki çok yüksek puanlar model başarısını göstermeyebilir. Gerçek kişilerin adlarını içerir. |
    | **İlgili ders** | [BVA103](../dersler/1-yariyil/bva103-veri-bilimi.md), [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md) |
    | **Atıf (APA 7)** | Kaggle. (2012). *Titanic—Machine learning from disaster* [Veri seti]. <https://www.kaggle.com/competitions/titanic> |

??? abstract "Adult (Census Income) · 48.842 kişi · ikili sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Barry Becker ve Ronny Kohavi, 1996; 1994 ABD nüfus sayımı veritabanından |
    | **Boyut** | 48.842 kişi × 14 öznitelik (yaş, eğitim, meslek, haftalık çalışma saati, ırk, cinsiyet…) |
    | **Görev** | İkili sınıflandırma: yıllık gelir 50.000 doları aşıyor mu? |
    | **Lisans** | CC BY 4.0 (UCI) |
    | **Erişim** | [UCI ML Repository](https://archive.ics.uci.edu/dataset/2/adult) · `ucimlrepo` paketi: `fetch_ucirepo(id=2)` |
    | **Yaygınlık** | Adil makine öğrenmesi araştırmalarında en çok kullanılan setlerden biri (Ding ve diğ., 2021); scikit-learn'ün Hugging Face kopyası: son 30 günde 3.828 indirme (2 Aralık 2026) |
    | **Sınırlılıklar** | 1994 verisidir; 50.000 dolar eşiği enflasyon nedeniyle anlamını yitirmiştir. Irk ve cinsiyet gibi hassas öznitelikler içerir. Ding ve diğ. (2021), setin güncel ABD Topluluk Araştırması verisinden türetilen *Folktables* ile değiştirilmesini önerir. |
    | **İlgili ders** | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA207](../dersler/3-yariyil/bva207-ozellik-muhendisligi.md), [Yapay Zekâ Etiği](../hukuk-ve-etik/yapay-zeka-yasasi-ve-etik.md) |
    | **Atıf (APA 7)** | Becker, B., & Kohavi, R. (1996). *Adult* [Veri seti]. UCI Machine Learning Repository. <https://doi.org/10.24432/C5XW20> |

??? abstract "California Housing · 20.640 bölge · regresyon"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | R. Kelley Pace ve Ronald Barry, 1997; 1990 ABD nüfus sayımından |
    | **Boyut** | 20.640 blok grubu × 8 öznitelik (medyan gelir, konut yaşı, ortalama oda sayısı, nüfus, enlem, boylam…) |
    | **Görev** | Regresyon: bölgedeki medyan konut değeri |
    | **Lisans** | Kaynakta belirtilmemiş (StatLib arşivi) |
    | **Erişim** | scikit-learn `fetch_california_housing()` |
    | **Yaygınlık** | scikit-learn'e yerleşik; scikit-learn, kullanımdan kaldırdığı Boston setinin yerine bu seti önerir |
    | **Sınırlılıklar** | 1990 verisidir; satırlar tek tek konutları değil blok grubu ortalamalarını gösterir. Hedef değişken yaklaşık 500.000 dolarda kesilmiştir; bu üst sınır regresyonda yığılma yaratır. |
    | **İlgili ders** | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md), [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) |
    | **Atıf (APA 7)** | Pace, R. K., & Barry, R. (1997). Sparse spatial autoregressions. *Statistics & Probability Letters, 33*(3), 291–297. <https://doi.org/10.1016/S0167-7152(96)00140-X> |

!!! danger "Kullanımdan kaldırılan bir örnek: Boston Housing"
    506 gözlem ve 13 öznitelikten oluşan Boston konut verisi (Harrison ve Rubinfeld, 1978) uzun yıllar regresyon derslerinin standart örneğiydi. scikit-learn bu seti 1.0 sürümünde kullanımdan kaldırdı, 1.2 sürümünde çıkardı. Gerekçe: setin yazarları "B" değişkenini, ırksal ayrışmanın konut fiyatlarını olumlu etkilediği varsayımıyla ve geri döndürülemez biçimde tasarlamıştı. Geliştiriciler, amaç veri bilimindeki etik sorunları incelemek değilse setin kullanılmamasını önerir; yerine California Housing ve Ames Housing setlerini gösterir. Eski bir kitapta ya da ders notunda bu seti görürseniz bu bağlamı bilerek okuyun.

### Görüntü

??? abstract "MNIST · 70.000 el yazısı rakam · görüntü sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Yann LeCun, Corinna Cortes, Christopher J. C. Burges, 1998; ABD NIST el yazısı verilerinden |
    | **Boyut** | 70.000 gri tonlamalı 28×28 görüntü (60.000 eğitim, 10.000 test); 10 sınıf |
    | **Görev** | Görüntü sınıflandırma |
    | **Lisans** | Hugging Face kopyasında MIT olarak etiketli |
    | **Erişim** | [Hugging Face](https://huggingface.co/datasets/ylecun/mnist) · Keras `keras.datasets.mnist` · torchvision `MNIST` |
    | **Yaygınlık** | Hugging Face'te son 30 günde 67.722 indirme (2 Aralık 2026); Keras ve torchvision'a yerleşik |
    | **Sınırlılıklar** | Günümüz modelleri için çok kolaydır ve gerçek dünya görüntülerini temsil etmez; Fashion-MNIST bu nedenle önerilmiştir (Xiao ve diğ., 2017). Özgün test kümesinden kaybolan 50.000 örnek QMNIST ile yeniden oluşturulmuştur (Yadav ve Bottou, 2019). Test kümesinde az sayıda etiket hatası da bulunur (Northcutt ve diğ., 2021). |
    | **İlgili ders** | [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md) |
    | **Atıf (APA 7)** | LeCun, Y., Cortes, C., & Burges, C. J. C. (2010). *MNIST handwritten digit database* [Veri seti]. AT&T Labs. <http://yann.lecun.com/exdb/mnist> |

??? abstract "Fashion-MNIST · 70.000 ürün görüntüsü · görüntü sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Han Xiao, Kashif Rasul, Roland Vollgraf (Zalando Research), 2017 |
    | **Boyut** | 70.000 gri tonlamalı 28×28 görüntü (60.000 eğitim, 10.000 test); 10 giysi sınıfı |
    | **Görev** | Görüntü sınıflandırma; MNIST ile birebir aynı biçimde, onun yerine geçmesi için tasarlandı |
    | **Lisans** | MIT |
    | **Erişim** | [GitHub](https://github.com/zalandoresearch/fashion-mnist) · [Hugging Face](https://huggingface.co/datasets/zalando-datasets/fashion_mnist) · Keras, PyTorch |
    | **Yaygınlık** | Hugging Face'te son 30 günde 24.797 indirme (2 Aralık 2026); Keras, PyTorch ve TensorFlow Datasets dahil pek çok kütüphaneye yerleşik |
    | **Sınırlılıklar** | Düşük çözünürlüklü, tek tip ürün fotoğraflarıdır (Zalando sitesindeki ön görünüm küçük resimleri); gerçek ortamda çekilmiş görüntülerden kolaydır. |
    | **İlgili ders** | [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md) |
    | **Atıf (APA 7)** | Xiao, H., Rasul, K., & Vollgraf, R. (2017). *Fashion-MNIST: A novel image dataset for benchmarking machine learning algorithms* (arXiv:1708.07747). arXiv. <https://doi.org/10.48550/arXiv.1708.07747> |

??? abstract "CIFAR-10 · 60.000 renkli görüntü · görüntü sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Alex Krizhevsky, Vinod Nair, Geoffrey Hinton (Toronto Üniversitesi), 2009; *80 Million Tiny Images* koleksiyonundan seçildi |
    | **Boyut** | 60.000 renkli 32×32 görüntü (50.000 eğitim, 10.000 test); 10 sınıf, sınıf başına 6.000 |
    | **Görev** | Görüntü sınıflandırma |
    | **Lisans** | Belirtilmemiş |
    | **Erişim** | [Toronto Üniversitesi](https://www.cs.toronto.edu/~kriz/cifar.html) · [Hugging Face](https://huggingface.co/datasets/uoft-cs/cifar10) · Keras, torchvision |
    | **Yaygınlık** | Hugging Face'te son 30 günde 253.749 indirme (2 Aralık 2026) |
    | **Sınırlılıklar** | Düşük çözünürlük. Test kümesinde eğitim kümesindekilere çok benzeyen görüntüler bulunmuştur (Barz ve Denzler, 2020). Kaynak koleksiyon *80 Million Tiny Images* saldırgan etiketler nedeniyle 2020'de geri çekilmiştir (Birhane ve Prabhu, 2021); CIFAR-10'un kendisi kullanımdadır. |
    | **İlgili ders** | [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md) |
    | **Atıf (APA 7)** | Krizhevsky, A. (2009). *Learning multiple layers of features from tiny images* [Teknik rapor]. University of Toronto. <https://www.cs.toronto.edu/~kriz/cifar.html> |

??? abstract "ImageNet (ILSVRC-2012) · 1,28 milyon görüntü · görüntü sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Jia Deng, Fei-Fei Li ve ekibi (Princeton ve Stanford), 2009; ILSVRC yarışması 2010–2017 |
    | **Boyut** | Tam koleksiyon 14 milyondan fazla görüntü ve yaklaşık 22.000 kavram; en çok kullanılan ILSVRC-2012 alt kümesi 1.000 sınıf, 1.281.167 eğitim, 50.000 doğrulama, 100.000 test görüntüsü |
    | **Görev** | Görüntü sınıflandırma ve nesne konumlandırma; derin öğrenmede ön eğitim |
    | **Lisans** | Yalnızca ticari olmayan araştırma ve eğitim amaçlı; erişim için kullanım koşullarının kabulü gerekir |
    | **Erişim** | [image-net.org](https://image-net.org/download.php) · [Hugging Face](https://huggingface.co/datasets/ILSVRC/imagenet-1k) (koşullu erişim) |
    | **Yaygınlık** | Hugging Face'te son 30 günde 95.281 indirme (2 Aralık 2026) |
    | **Sınırlılıklar** | Doğrulama kümesinin en az %6'sında etiket hatası olduğu tahmin edilmiştir (Northcutt ve diğ., 2021). Kişi kategorilerindeki sorunlu ve saldırgan etiketler 2019–2020'de filtrelenmiştir (Yang ve diğ., 2020). |
    | **İlgili ders** | [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md), [BVA219](../dersler/3-yariyil/bva219-yapay-zeka-teknolojileri.md) |
    | **Atıf (APA 7)** | Russakovsky, O., Deng, J., Su, H., Krause, J., Satheesh, S., Ma, S., Huang, Z., Karpathy, A., Khosla, A., Bernstein, M., Berg, A. C., & Fei-Fei, L. (2015). ImageNet large scale visual recognition challenge. *International Journal of Computer Vision, 115*(3), 211–252. <https://doi.org/10.1007/s11263-015-0816-y> |

??? abstract "COCO · 330.000 görüntü · nesne algılama"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Tsung-Yi Lin ve diğ. (Microsoft ve çeşitli üniversiteler), 2014 |
    | **Boyut** | 330.000 görüntü (200.000'den fazlası etiketli); 80 nesne kategorisinde 1,5 milyon nesne örneği; görüntü başına 5 altyazı |
    | **Görev** | Nesne algılama, örnek bölütleme, anahtar nokta tespiti, görüntü altyazılama |
    | **Lisans** | Etiketler CC BY 4.0; görüntülerin telif hakkı sahiplerindedir ve Flickr kullanım koşullarına tabidir |
    | **Erişim** | [cocodataset.org](https://cocodataset.org/) · torchvision `CocoDetection` |
    | **Yaygınlık** | torchvision'a yerleşik; nesne algılama çalışmalarının standart değerlendirme verisi. Resmî bir Hugging Face kopyası olmadığından indirme sayısı verilemedi. |
    | **Sınırlılıklar** | Görüntüler Flickr'dan toplandığından kişi içeren fotoğraflarda gizlilik ve rıza soruları doğar; büyük veri setlerindeki bu tür sorunlar Paullada ve diğ. (2021) tarafından tartışılmıştır. |
    | **İlgili ders** | [BVA213](../dersler/3-yariyil/bva213-derin-ogrenmenin-temelleri.md), [BVA219](../dersler/3-yariyil/bva219-yapay-zeka-teknolojileri.md) |
    | **Atıf (APA 7)** | Lin, T.-Y., Maire, M., Belongie, S., Hays, J., Perona, P., Ramanan, D., Dollár, P., & Zitnick, C. L. (2014). Microsoft COCO: Common objects in context. In *Computer Vision – ECCV 2014* (pp. 740–755). Springer. <https://doi.org/10.1007/978-3-319-10602-1_48> |

### Metin

??? abstract "IMDb film yorumları · 50.000 yorum · duygu analizi"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Andrew L. Maas ve diğ. (Stanford Üniversitesi), 2011 |
    | **Boyut** | 50.000 etiketli film yorumu (25.000 eğitim, 25.000 test) ve 50.000 etiketsiz yorum |
    | **Görev** | İkili duygu sınıflandırma (olumlu/olumsuz) |
    | **Lisans** | Belirtilmemiş; kullananlardan ACL 2011 makalesine atıf istenir |
    | **Erişim** | [Stanford](https://ai.stanford.edu/~amaas/data/sentiment/) · Keras `keras.datasets.imdb` · Hugging Face `stanfordnlp/imdb` |
    | **Yaygınlık** | Keras ve TensorFlow Datasets'e yerleşik |
    | **Sınırlılıklar** | Yalnızca İngilizce; yorumlar kutuplaşmış olarak seçilmiştir (nötr yorum yoktur), bu yüzden gerçek dünyadan kolaydır. Test kümesinde etiket hataları bulunmuştur (Northcutt ve diğ., 2021). |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md) |
    | **Atıf (APA 7)** | Maas, A. L., Daly, R. E., Pham, P. T., Huang, D., Ng, A. Y., & Potts, C. (2011). Learning word vectors for sentiment analysis. In *Proceedings of the 49th Annual Meeting of the Association for Computational Linguistics: Human Language Technologies* (pp. 142–150). <https://aclanthology.org/P11-1015> |

??? abstract "20 Newsgroups · 18.846 ileti · metin sınıflandırma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Ken Lang, 1995 |
    | **Boyut** | 18.846 haber grubu iletisi, 20 konu (scikit-learn: 11.314 eğitim, 7.532 test) |
    | **Görev** | Metin sınıflandırma ve kümeleme |
    | **Lisans** | Belirtilmemiş |
    | **Erişim** | scikit-learn `fetch_20newsgroups()` |
    | **Yaygınlık** | scikit-learn'e yerleşik |
    | **Sınırlılıklar** | 1990'ların Usenet dili. İletilerin başlık, imza ve alıntı kısımları sınıfı ele verir; scikit-learn belgeleri gerçekçi bir değerlendirme için bunların çıkarılmasını önerir: `remove=("headers", "footers", "quotes")`. Etiket hataları da bildirilmiştir (Northcutt ve diğ., 2021). |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md), [BVA102](../dersler/2-yariyil/bva102-veri-madenciligi.md) |
    | **Atıf (APA 7)** | Lang, K. (1995). NewsWeeder: Learning to filter netnews. In *Machine Learning Proceedings 1995* (pp. 331–339). Morgan Kaufmann. <https://doi.org/10.1016/B978-1-55860-377-6.50048-7> |

??? abstract "CoNLL-2003 · 20.744 cümle · varlık adı tanıma"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Erik F. Tjong Kim Sang ve Fien De Meulder, 2003 |
    | **Boyut** | İngilizce bölüm Reuters haberlerinden: 14.041 eğitim, 3.250 doğrulama, 3.453 test cümlesi; 4 varlık türü (kişi, yer, kurum, diğer) |
    | **Görev** | Adlandırılmış varlık tanıma (NER) |
    | **Lisans** | Yalnızca etiketler dağıtılır; metinler için Reuters derleminin (RCV1) lisansı gerekir |
    | **Erişim** | [CoNLL-2003](https://www.clips.uantwerpen.be/conll2003/ner/) · Hugging Face `eriktks/conll2003` |
    | **Yaygınlık** | Varlık adı tanımanın standart kıyaslama verisi; BERT'in değerlendirildiği görevlerden biri (Devlin ve diğ., 2019) |
    | **Sınırlılıklar** | 1996–1997 haber metinleridir. Test cümlelerinin yaklaşık %5'inde etiket hatası bulunmuştur (Wang, Shang ve diğ., 2019). |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md) |
    | **Atıf (APA 7)** | Tjong Kim Sang, E. F., & De Meulder, F. (2003). Introduction to the CoNLL-2003 shared task: Language-independent named entity recognition. In *Proceedings of the Seventh Conference on Natural Language Learning at HLT-NAACL 2003* (pp. 142–147). <https://aclanthology.org/W03-0419> |

??? abstract "SQuAD · 100.000+ soru · soru yanıtlama"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Pranav Rajpurkar ve diğ. (Stanford Üniversitesi), 2016; SQuAD 2.0: 2018 |
    | **Boyut** | SQuAD 1.1: Vikipedi makaleleri üzerine 100.000'den fazla soru (87.599 eğitim, 10.570 doğrulama); 2.0 sürümü 50.000'den fazla yanıtsız soru ekler |
    | **Görev** | Okuduğunu anlama, metinden yanıt çıkarma |
    | **Lisans** | CC BY-SA 4.0 |
    | **Erişim** | [SQuAD Explorer](https://rajpurkar.github.io/SQuAD-explorer/) · [Hugging Face](https://huggingface.co/datasets/rajpurkar/squad) |
    | **Yaygınlık** | Hugging Face'te son 30 günde 240.919 indirme (2 Aralık 2026) |
    | **Sınırlılıklar** | 1.1 sürümünde yanıt her zaman metnin içindedir, yani model "yanıt yok" diyemez; 2.0 sürümü bu eksiği gidermek için yanıtsız sorular ekledi (Rajpurkar ve diğ., 2018). Yalnızca İngilizcedir. |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md), [BVA118](../dersler/2-yariyil/bva118-uretken-yapay-zekalar.md) |
    | **Atıf (APA 7)** | Rajpurkar, P., Zhang, J., Lopyrev, K., & Liang, P. (2016). SQuAD: 100,000+ questions for machine comprehension of text. In *Proceedings of the 2016 Conference on Empirical Methods in Natural Language Processing* (pp. 2383–2392). <https://doi.org/10.18653/v1/D16-1264> |

??? abstract "GLUE · 9 görev · dil anlama kıyaslaması"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Alex Wang ve diğ. (New York Üniversitesi, Washington Üniversitesi, DeepMind), 2018 |
    | **Boyut** | 9 görev (CoLA, SST-2, MRPC, STS-B, QQP, MNLI, QNLI, RTE, WNLI) ve bir tanı kümesi |
    | **Görev** | Genel dil anlama: dil bilgisi uygunluğu, duygu, anlam benzerliği, çıkarım |
    | **Lisans** | Her alt görevin kendi lisansı vardır |
    | **Erişim** | [gluebenchmark.com](https://gluebenchmark.com/) · Hugging Face `nyu-mll/glue` |
    | **Yaygınlık** | BERT ve sonraki dil modellerinin standart değerlendirme ölçütü (Devlin ve diğ., 2019) |
    | **Sınırlılıklar** | Modeller kısa sürede insan başarımına yaklaştığı için daha zor bir kıyaslama olan SuperGLUE geliştirildi (Wang, Pruksachatkun ve diğ., 2019). Yalnızca İngilizcedir. |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md), [BVA118](../dersler/2-yariyil/bva118-uretken-yapay-zekalar.md) |
    | **Atıf (APA 7)** | Wang, A., Singh, A., Michael, J., Hill, F., Levy, O., & Bowman, S. R. (2019). GLUE: A multi-task benchmark and analysis platform for natural language understanding. In *International Conference on Learning Representations (ICLR 2019)*. <https://openreview.net/forum?id=rJ4km2R5t7> |

### Zaman serisi ve büyük veri

??? abstract "AirPassengers · 144 aylık gözlem · zaman serisi"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | G. E. P. Box ve G. M. Jenkins'in zaman serisi kitabından; R `datasets` paketiyle dağıtılır |
    | **Boyut** | 144 aylık gözlem (1949–1960): uluslararası hava yolu yolcu sayıları (bin kişi) |
    | **Görev** | Zaman serisi tahmini; trend ve çarpımsal mevsimsellik |
    | **Lisans** | R ile dağıtılır |
    | **Erişim** | R `AirPassengers` · Python sktime `load_airline()` |
    | **Yaygınlık** | R'ye yerleşik; mevsimsel ARIMA öğretiminin klasik örneği |
    | **Sınırlılıklar** | Tek, kısa ve eski bir seridir; yöntemleri karşılaştırmak için yetersizdir. M4 gibi çok serili kıyaslamalar bu nedenle geliştirilmiştir. |
    | **İlgili ders** | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md) |
    | **Atıf (APA 7)** | R Core Team. (2025). *R: A language and environment for statistical computing* [AirPassengers veri seti, datasets paketi]. R Foundation for Statistical Computing. <https://www.R-project.org/> |

??? abstract "M4 · 100.000 zaman serisi · tahmin kıyaslaması"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Spyros Makridakis, Evangelos Spiliotis, Vassilios Assimakopoulos; M4 yarışması, 2018 |
    | **Boyut** | 100.000 zaman serisi; yıllık, çeyreklik, aylık, haftalık, günlük ve saatlik |
    | **Görev** | Çok serili tahmin kıyaslaması |
    | **Lisans** | Kaynakta belirtilmemiş |
    | **Erişim** | [GitHub: Mcompetitions/M4-methods](https://github.com/Mcompetitions/M4-methods) |
    | **Yaygınlık** | Yarışmada 61 tahmin yöntemi karşılaştırıldı (Makridakis ve diğ., 2020); GluonTS gibi tahmin kütüphanelerinde hazır veri olarak sunulur |
    | **Sınırlılıklar** | Serilerin kaynağı anonimdir; sektör bağlamı ve açıklayıcı değişken yoktur. |
    | **İlgili ders** | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md) |
    | **Atıf (APA 7)** | Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2020). The M4 Competition: 100,000 time series and 61 forecasting methods. *International Journal of Forecasting, 36*(1), 54–74. <https://doi.org/10.1016/j.ijforecast.2019.04.014> |

??? abstract "New York taksi yolculukları (NYC TLC) · 2009'dan beri · büyük veri"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | New York Taksi ve Limuzin Komisyonu (TLC); 2009'dan beri |
    | **Boyut** | Aylık dosyalar; sarı taksi, yeşil taksi ve araç kiralama (FHV) yolculukları; yılda yüz milyonlarca kayıt |
    | **Görev** | Büyük veri işleme, talep tahmini, mekânsal analiz |
    | **Lisans** | New York Şehri açık veri kullanım koşulları |
    | **Erişim** | [TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) (2022'den beri Parquet biçiminde) |
    | **Yaygınlık** | Büyük veri sistemlerinin belgelerinde örnek veri olarak kullanılır (ör. ClickHouse) |
    | **Sınırlılıklar** | Kayıtlar teknoloji sağlayıcılarından gelir ve TLC doğruluk garantisi vermez; negatif ücret, sıfır mesafe gibi hatalı satırlar bulunur. Gizlilik nedeniyle 2016 ortasından sonra koordinatlar yerine bölge (taxi zone) kodları verilir. |
    | **İlgili ders** | [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md), [BVA203](../dersler/3-yariyil/bva203-buyuk-veri-icin-bulut-bilisim.md), [BVA112](../dersler/2-yariyil/bva112-veritabani-teknolojileri.md) |
    | **Atıf (APA 7)** | New York City Taxi and Limousine Commission. (2026). *TLC trip record data* [Veri seti]. <https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page> |

??? abstract "MovieLens · 100 bin–32 milyon puan · öneri sistemleri"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | GroupLens Araştırma Grubu (Minnesota Üniversitesi); ilk sürüm 1998 |
    | **Boyut** | Öğretim için 100K sürümü (943 kullanıcı, 1.682 film, 100.000 puan); en büyük güncel sürüm 32M (yaklaşık 32 milyon puan) |
    | **Görev** | Öneri sistemleri (iş birlikçi filtreleme), puan tahmini |
    | **Lisans** | Araştırma amaçlı; ticari kullanım için izin, her kullanımda atıf gerekir |
    | **Erişim** | [grouplens.org](https://grouplens.org/datasets/movielens/) · TensorFlow Datasets `movielens` |
    | **Yaygınlık** | Öneri sistemleri araştırmasının standart verisi; TensorFlow Datasets'e yerleşik |
    | **Sınırlılıklar** | Puanlar MovieLens sitesinin gönüllü kullanıcılarından gelir; genel film izleyicisini temsil etmez. |
    | **İlgili ders** | [BVA104](../dersler/2-yariyil/bva104-makine-ogrenmesinin-temelleri.md), [BVA205](../dersler/3-yariyil/bva205-sosyal-ag-analizi.md), [BVA219](../dersler/3-yariyil/bva219-yapay-zeka-teknolojileri.md) |
    | **Atıf (APA 7)** | Harper, F. M., & Konstan, J. A. (2015). The MovieLens datasets: History and context. *ACM Transactions on Interactive Intelligent Systems, 5*(4), Article 19. <https://doi.org/10.1145/2827872> |

??? abstract "Vikipedi dökümleri · 300'den fazla dil · metin derlemi"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Wikimedia Vakfı; düzenli aralıklarla yayımlanır |
    | **Boyut** | 300'den fazla dilde Vikipedi'nin tam metni ve düzenleme geçmişi; İngilizce döküm sıkıştırılmış hâlde onlarca gigabayttır |
    | **Görev** | Dil modeli ön eğitimi, metin madenciliği, bağlantı (ağ) analizi |
    | **Lisans** | CC BY-SA 4.0 ve GFDL |
    | **Erişim** | [dumps.wikimedia.org](https://dumps.wikimedia.org/) · Hugging Face `wikimedia/wikipedia` |
    | **Yaygınlık** | BERT'in ön eğitim verisinin bir parçasıdır (Devlin ve diğ., 2019) |
    | **Sınırlılıklar** | İçerik ve editör çeşitliliği dengeli değildir; örneğin kadınlarla ilgili maddeler farklı dil ve bağlantı örüntüleri gösterir (Wagner ve diğ., 2016). |
    | **İlgili ders** | [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md), [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md), [BVA205](../dersler/3-yariyil/bva205-sosyal-ag-analizi.md) |
    | **Atıf (APA 7)** | Wikimedia Foundation. (2026). *Wikimedia downloads* [Veri seti]. <https://dumps.wikimedia.org/> |

??? abstract "Common Crawl · 2008'den beri · web arşivi"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Common Crawl Vakfı (kâr amacı gütmeyen); 2008'den beri |
    | **Boyut** | Düzenli web taramalarından oluşan petabayt ölçeğinde arşiv (WARC, WAT, WET dosyaları) |
    | **Görev** | Web ölçeğinde metin madenciliği, dil modeli ön eğitimi |
    | **Lisans** | Common Crawl kullanım koşulları; içeriklerin telif hakkı sahiplerindedir |
    | **Erişim** | [commoncrawl.org](https://commoncrawl.org/) (Amazon S3 üzerinden) |
    | **Yaygınlık** | GPT-3'ün eğitim karışımının %60'ı filtrelenmiş Common Crawl verisidir (Brown ve diğ., 2020) |
    | **Sınırlılıklar** | Ham veri istenmeyen, yanlı ve kişisel içerik barındırır. Filtrelenmiş türevlerde bile makine üretimi metinler bulunduğu ve kara liste filtrelerinin azınlıklarla ilgili metinleri orantısız elediği belgelenmiştir (Dodge ve diğ., 2021). |
    | **İlgili ders** | [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md), [BVA118](../dersler/2-yariyil/bva118-uretken-yapay-zekalar.md) |
    | **Atıf (APA 7)** | Common Crawl Foundation. (2026). *Common Crawl* [Veri seti]. <https://commoncrawl.org/> |

### Türkiye

Türkiye'de veri uzmanlarının sık başvurduğu kamu verileri ile Türkçe doğal dil işleme alanının bilinen veri setleri.

**Kamu ve kurum verileri**

??? abstract "TÜİK Tüketici Fiyat Endeksi (TÜFE) · aylık · resmî istatistik"

    | Künye | |
    |---|---|
    | **Hazırlayan** | Türkiye İstatistik Kurumu (TÜİK) |
    | **Kapsam** | Aylık tüketici fiyat endeksi; harcama grupları ve alt kalemler |
    | **Görev** | Enflasyon analizi, zaman serisi, görselleştirme |
    | **Lisans** | Kurumun kullanım koşulları geçerlidir |
    | **Erişim** | [TÜİK Veri Portalı](https://data.tuik.gov.tr/) |
    | **Yaygınlık dayanağı** | Resmî istatistik; kurum kullanım sayısı yayımlamaz |
    | **Sınırlılıklar** | Baz yılı, sepet ve ağırlıklar dönemsel olarak güncellenir; uzun dönemli karşılaştırmalarda yöntem notları okunmalıdır. |
    | **İlgili ders** | [BVA107](../dersler/1-yariyil/bva107-istatistik-ve-olasilik.md), [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md), [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) |
    | **Atıf (APA 7)** | Türkiye İstatistik Kurumu. (2026). *Tüketici fiyat endeksi* [Veri seti]. <https://data.tuik.gov.tr/> |

??? abstract "TCMB döviz kuru ve faiz serileri (EVDS) · günlük/aylık · finans"

    | Künye | |
    |---|---|
    | **Hazırlayan** | Türkiye Cumhuriyet Merkez Bankası (TCMB) |
    | **Kapsam** | Döviz kurları, faiz oranları, para ve banka istatistikleri, ödemeler dengesi gibi alanlarda çok sayıda zaman serisi |
    | **Görev** | Finansal ve makroekonomik zaman serisi analizi |
    | **Lisans** | Kurumun kullanım koşulları geçerlidir |
    | **Erişim** | [EVDS](https://evds2.tcmb.gov.tr/) · API anahtarıyla programlı erişim |
    | **Yaygınlık dayanağı** | Merkez bankasının resmî veri dağıtım sistemi; kullanım sayısı yayımlanmaz |
    | **Sınırlılıklar** | Seri kodları ve tanımları zamanla değişebilir; tatil günlerinde gözlem yoktur. |
    | **İlgili ders** | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md), [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) |
    | **Atıf (APA 7)** | Türkiye Cumhuriyet Merkez Bankası. (2026). *Elektronik veri dağıtım sistemi (EVDS)* [Veri seti]. <https://evds2.tcmb.gov.tr/> |

??? abstract "EPİAŞ piyasa takas fiyatı ve tüketim · saatlik · enerji"

    | Künye | |
    |---|---|
    | **Hazırlayan** | Enerji Piyasaları İşletme A.Ş. (EPİAŞ) |
    | **Kapsam** | Saatlik piyasa takas fiyatı (PTF), gerçek zamanlı elektrik tüketimi ve üretim verileri |
    | **Görev** | Elektrik fiyatı ve talep tahmini |
    | **Lisans** | Platformun kullanım koşulları geçerlidir |
    | **Erişim** | [EPİAŞ Şeffaflık Platformu](https://seffaflik.epias.com.tr/) |
    | **Yaygınlık dayanağı** | Elektrik piyasasının resmî şeffaflık platformu; kullanım sayısı yayımlanmaz |
    | **Sınırlılıklar** | Piyasa kuralları ve azami fiyat limitleri zaman içinde değişir; dönemler arası karşılaştırmada dikkate alınmalıdır. |
    | **İlgili ders** | [BVA108](../dersler/2-yariyil/bva108-ileri-veri-analitigi.md), [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md) |
    | **Atıf (APA 7)** | Enerji Piyasaları İşletme A.Ş. (2026). *EPİAŞ şeffaflık platformu* [Veri seti]. <https://seffaflik.epias.com.tr/> |

??? abstract "İBB saatlik toplu ulaşım veri seti · saatlik · kent hareketliliği"

    | Künye | |
    |---|---|
    | **Hazırlayan** | İstanbul Büyükşehir Belediyesi (İBB) Açık Veri Portalı |
    | **Kapsam** | Saat, ulaşım türü (karayolu, raylı, deniz), hat ve aktarma türüne göre yolculuk sayısı ve tekil yolcu sayısı |
    | **Görev** | Kentsel hareketlilik analizi, talep tahmini, görselleştirme |
    | **Lisans** | Portalın açık veri lisansı geçerlidir |
    | **Erişim** | [İBB Açık Veri Portalı](https://data.ibb.gov.tr/dataset/hourly-public-transport-data-set) |
    | **Yaygınlık dayanağı** | Türkiye'nin en kapsamlı belediye açık veri portallarından birinin temel ulaşım veri seti; kullanım sayısı bu sayfada yayımlanmaz |
    | **Sınırlılıklar** | Veriler toplulaştırılmıştır, bireysel yolculuk içermez; aylık dosyalar hâlinde yayımlanır, dönemler arasında hat adları değişebilir. |
    | **İlgili ders** | [BVA106](../dersler/2-yariyil/bva106-buyuk-veri-teknolojileri.md), [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) |
    | **Atıf (APA 7)** | İstanbul Büyükşehir Belediyesi. (2026). *Saatlik toplu ulaşım veri seti* [Veri seti]. İBB Açık Veri Portalı. <https://data.ibb.gov.tr/dataset/hourly-public-transport-data-set> |

??? abstract "AFAD ve Kandilli deprem katalogları · olay bazlı · yer bilimleri"

    | Künye | |
    |---|---|
    | **Hazırlayan** | AFAD Deprem Dairesi Başkanlığı; Boğaziçi Üniversitesi Kandilli Rasathanesi ve Deprem Araştırma Enstitüsü |
    | **Kapsam** | Depremlerin tarihi, saati, konumu (enlem, boylam), derinliği ve büyüklüğü |
    | **Görev** | Mekânsal ve zamansal analiz, harita ve görselleştirme |
    | **Lisans** | Kurumların kullanım koşulları geçerlidir |
    | **Erişim** | [AFAD Deprem](https://deprem.afad.gov.tr/) · [Kandilli Rasathanesi](http://www.koeri.boun.edu.tr/) |
    | **Yaygınlık dayanağı** | Türkiye'nin resmî deprem izleme kurumlarının katalogları; kullanım sayısı yayımlanmaz |
    | **Sınırlılıklar** | Kurumlar farklı büyüklük türleri (ör. ML, Mw) kullanabilir; ölçüm ağı zamanla geliştiği için eski yıllarda küçük depremler eksik kaydedilmiştir. |
    | **İlgili ders** | [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md), [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md) |
    | **Atıf (APA 7)** | Afet ve Acil Durum Yönetimi Başkanlığı. (2026). *Deprem kataloğu* [Veri seti]. <https://deprem.afad.gov.tr/> |

??? abstract "YÖK Atlas yerleştirme istatistikleri · yıllık · eğitim"

    | Künye | |
    |---|---|
    | **Hazırlayan** | Yükseköğretim Kurulu (YÖK) |
    | **Kapsam** | Lisans ve ön lisans programlarının kontenjanı, yerleşen sayısı, taban puanı, başarı sırası ve yerleşenlerin profili |
    | **Görev** | Eğitim analitiği, programlar arası karşılaştırma ve görselleştirme |
    | **Lisans** | Kurumun kullanım koşulları geçerlidir |
    | **Erişim** | [yokatlas.yok.gov.tr](https://yokatlas.yok.gov.tr/) |
    | **Yaygınlık dayanağı** | Aday öğrencilerin tercih döneminde başvurduğu resmî kaynak; kullanım sayısı yayımlanmaz |
    | **Sınırlılıklar** | Veriler program sayfalarında sunulur; toplu indirme ve otomatik veri toplama için sitenin kullanım koşullarını kontrol edin. |
    | **İlgili ders** | [BVA201](../dersler/3-yariyil/bva201-uygulamali-veri-analizi.md), [BVA209](../dersler/3-yariyil/bva209-veri-gorsellestirme.md) |
    | **Atıf (APA 7)** | Yükseköğretim Kurulu. (2026). *YÖK Atlas* [Veri seti]. <https://yokatlas.yok.gov.tr/> |

**Türkçe dil verileri**

??? abstract "BOUN Treebank · 9.761 cümle · Türkçe sözdizimi"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Boğaziçi Üniversitesi TABILAB, TÜBİTAK desteğiyle (Türk ve diğ., 2022); Universal Dependencies'te v2.7'den (2020) beri |
    | **Boyut** | 9.761 elle etiketlenmiş cümle; Türkçe Ulusal Derlem'den deneme, gazete, öğretici metin, popüler kültür ve biyografi metinleri |
    | **Görev** | Bağlılık çözümleme, sözcük türü ve biçimbilimsel etiketleme |
    | **Lisans** | CC BY-SA 4.0 |
    | **Erişim** | [UD Turkish BOUN](https://universaldependencies.org/treebanks/tr_boun) · [GitHub](https://github.com/UniversalDependencies/UD_Turkish-BOUN) |
    | **Yaygınlık** | Universal Dependencies projesine dahil; yazarlarına göre en büyük Türkçe UD ağaç bankası |
    | **Sınırlılıklar** | Kurgu dışı yazılı metinlerden oluşur; sosyal medya ve konuşma dilini kapsamaz. |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md) |
    | **Atıf (APA 7)** | Türk, U., Atmaca, F., Özateş, Ş. B., Berk, G., Bedir, S. T., Köksal, A., Öztürk Başaran, B., Güngör, T., & Özgür, A. (2022). Resources for Turkish dependency parsing: Introducing the BOUN Treebank and the BoAT annotation tool. *Language Resources and Evaluation, 56*, 259–307. <https://doi.org/10.1007/s10579-021-09558-0> |

??? abstract "OffensEval-TR · 36.232 tweet · saldırgan dil tespiti"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Çağrı Çöltekin (Tübingen Üniversitesi), 2020 |
    | **Boyut** | Nisan 2018–Eylül 2019 arasından rastgele seçilmiş 36.232 tweet; yaklaşık %19'u saldırgan dil içerir (Hugging Face sürümü: 31.756 eğitim, 3.528 test) |
    | **Görev** | Saldırgan dil tespiti ve hedefe göre alt sınıflandırma |
    | **Lisans** | Hugging Face kartında CC BY 2.0 |
    | **Erişim** | [Proje sayfası](https://coltekin.github.io/offensive-turkish/) · [Hugging Face](https://huggingface.co/datasets/coltekin/offenseval2020_tr) |
    | **Yaygınlık** | SemEval-2020 OffensEval yarışmasının Türkçe verisi; Hugging Face'te son 30 günde 193 indirme (2 Aralık 2026) |
    | **Sınırlılıklar** | Kullanıcı adları ve bağlantılar maskelenmiş olsa da tweetler kişisel veri niteliği taşıyabilir; saldırganlık yargısı etiketleyiciye göre değişebilir. |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md) |
    | **Atıf (APA 7)** | Çöltekin, Ç. (2020). A corpus of Turkish offensive language on social media. In *Proceedings of the Twelfth Language Resources and Evaluation Conference* (pp. 6174–6184). European Language Resources Association. <https://aclanthology.org/2020.lrec-1.758> |

??? abstract "Mukayese · çok görevli · Türkçe NLP kıyaslaması"

    | Künye | |
    |---|---|
    | **Hazırlayan, yıl** | Ali Safaya, Emirhan Kurtuluş, Arda Göktoğan, Deniz Yuret (Koç Üniversitesi KUIS AI), 2022 |
    | **Boyut** | Birden çok Türkçe doğal dil işleme görevi için kıyaslama derlemi; dil modelleme, cümle bölütleme ve yazım denetimi için dört yeni veri seti |
    | **Görev** | Türkçe dil modellerini ve araçlarını aynı koşullarda karşılaştırma |
    | **Lisans** | Alt veri setlerine göre değişir |
    | **Erişim** | [GitHub: alisafaya/mukayese](https://github.com/alisafaya/mukayese) |
    | **Yaygınlık** | Türkçede düzenli kıyaslama eksikliğini gidermek için hazırlanmıştır (Safaya ve diğ., 2022) |
    | **Sınırlılıklar** | Görevlere göre veri büyüklüğü ve lisans farklıdır; her alt set ayrıca incelenmelidir. |
    | **İlgili ders** | [BVA110](../dersler/2-yariyil/bva110-dogal-dil-isleme.md), [BVA118](../dersler/2-yariyil/bva118-uretken-yapay-zekalar.md) |
    | **Atıf (APA 7)** | Safaya, A., Kurtuluş, E., Göktoğan, A., & Yuret, D. (2022). Mukayese: Turkish NLP strikes back. In *Findings of the Association for Computational Linguistics: ACL 2022* (pp. 846–863). <https://doi.org/10.18653/v1/2022.findings-acl.69> |


## Kendi verinizi üretmek

??? tip "Sentetik veri, anket ve web'den toplama"

    - **Sentetik veri:** Rehberdeki [`uret_veri.py`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/ornekler/veri/uret_veri.py) betiği, mevsimsellik, enflasyon ve kirli kayıtlar içeren gerçekçi bir veri setinin nasıl üretileceğini gösterir. Python'daki **Faker** kütüphanesi Türkçe ad ve adres üretebilir (`Faker("tr_TR")`).
    - **Anket:** Google Forms veya Microsoft Forms ile kendi anketinizi yapın ([BVA121](../dersler/1-yariyil/bva121-arastirma-yontem-ve-teknikleri.md)). Katılımcılara aydınlatma metni sunmayı unutmayın.
    - **Web'den veri toplama:** Sitenin kullanım koşullarına ve `robots.txt` dosyasına uyun. Mümkünse sitenin resmî API'sini kullanın.

## Lisans ve etik uyarıları

!!! warning "Açık veri her şeye izin vermez"
    - **Lisansı okuyun:** CC BY (kaynak göstererek her tür kullanım), CC BY-NC (ticari olmayan kullanım), ODbL (OpenStreetMap: türetilen veritabanı da aynı lisansla paylaşılır) gibi farklı koşullar vardır.
    - **Kaynağı belirtin:** Portfolyo projelerinizde veri kaynağını, indirme tarihini ve lisansı README'ye yazın.
    - **Kişisel veriye dikkat:** "Herkese açık" sosyal medya verisi de kişisel veridir. Kullanıcı adlarını ve kişileri tanımlayan bilgileri yayımlamayın ([KVKK](../hukuk-ve-etik/kvkk.md)).
    - **Veri kartı yazın:** Veri setinin nasıl toplandığını, eksiklerini ve kimleri temsil etmediğini kısaca belgeleyin ([Yapay Zekâ Etiği](../hukuk-ve-etik/yapay-zeka-yasasi-ve-etik.md)).

## Kaynaklar

??? quote "Kaynakları göster (23)"

    - Barz, B., & Denzler, J. (2020). Do we train on test data? Purging CIFAR of near-duplicates. *Journal of Imaging, 6*(6), 41. <https://doi.org/10.3390/jimaging6060041>
    - Birhane, A., & Prabhu, V. U. (2021). Large image datasets: A pyrrhic win for computer vision? In *2021 IEEE Winter Conference on Applications of Computer Vision (WACV)* (pp. 1536–1546). <https://doi.org/10.1109/WACV48630.2021.00158>
    - Brown, T. B. ve diğ. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems, 33*, 1877–1901. <https://doi.org/10.48550/arXiv.2005.14165>
    - Creative Commons. *About CC Licenses*. <https://creativecommons.org/share-your-work/cclicenses/>
    - Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. In *Proceedings of NAACL-HLT 2019* (pp. 4171–4186). <https://doi.org/10.18653/v1/N19-1423>
    - Ding, F., Hardt, M., Miller, J., & Schmidt, L. (2021). Retiring Adult: New datasets for fair machine learning. *Advances in Neural Information Processing Systems, 34*. <https://doi.org/10.48550/arXiv.2108.04884>
    - Dodge, J., Sap, M., Marasović, A., Agnew, W., Ilharco, G., Groeneveld, D., Mitchell, M., & Gardner, M. (2021). Documenting large webtext corpora: A case study on the Colossal Clean Crawled Corpus. In *Proceedings of EMNLP 2021* (pp. 1286–1305). <https://doi.org/10.18653/v1/2021.emnlp-main.98>
    - Gebru, T. ve diğ. (2021). Datasheets for Datasets. *Communications of the ACM*, 64(12), 86–92. <https://doi.org/10.1145/3458723>
    - Horst, A. M., Hill, A. P., & Gorman, K. B. (2022). Palmer Archipelago penguin data in the palmerpenguins R package: An alternative to Anderson's irises. *The R Journal, 14*(1), 244–254. <https://doi.org/10.32614/RJ-2022-020>
    - Hugging Face. (2026). *Datasets* [Platform; indirme sayıları 2 Aralık 2026 tarihinde okundu]. <https://huggingface.co/datasets>
    - Koch, B., Denton, E., Hanna, A., & Foster, J. G. (2021). Reduced, reused and recycled: The life of a dataset in machine learning research. In *Proceedings of the NeurIPS Datasets and Benchmarks Track*. <https://doi.org/10.48550/arXiv.2112.01716>
    - Northcutt, C. G., Athalye, A., & Mueller, J. (2021). Pervasive label errors in test sets destabilize machine learning benchmarks. In *Proceedings of the NeurIPS Datasets and Benchmarks Track*. <https://doi.org/10.48550/arXiv.2103.14749>
    - Open Knowledge Foundation. *Open Definition 2.1*. <https://opendefinition.org/od/2.1/en/>
    - Paullada, A., Raji, I. D., Bender, E. M., Denton, E., & Hanna, A. (2021). Data and its (dis)contents: A survey of dataset development and use in machine learning research. *Patterns, 2*(11), 100336. <https://doi.org/10.1016/j.patter.2021.100336>
    - Rajpurkar, P., Jia, R., & Liang, P. (2018). Know what you don't know: Unanswerable questions for SQuAD. In *Proceedings of ACL 2018* (pp. 784–789). <https://doi.org/10.18653/v1/P18-2124>
    - scikit-learn developers. (2026). *Dataset loading utilities* [Yazılım belgesi]. <https://scikit-learn.org/stable/datasets.html>
    - Unwin, A., & Kleinman, K. (2021). The iris data set: In search of the source of virginica. *Significance, 18*(6), 26–29. <https://doi.org/10.1111/1740-9713.01589>
    - Wagner, C., Graells-Garrido, E., Garcia, D., & Menczer, F. (2016). Women through the glass ceiling: Gender asymmetries in Wikipedia. *EPJ Data Science, 5*, Article 5. <https://doi.org/10.1140/epjds/s13688-016-0066-4>
    - Wang, A., Pruksachatkun, Y., Nangia, N., Singh, A., Michael, J., Hill, F., Levy, O., & Bowman, S. R. (2019). SuperGLUE: A stickier benchmark for general-purpose language understanding systems. *Advances in Neural Information Processing Systems, 32*. <https://doi.org/10.48550/arXiv.1905.00537>
    - Wang, Z., Shang, J., Liu, L., Lu, L., Liu, J., & Han, J. (2019). CrossWeigh: Training named entity tagger from imperfect annotations. In *Proceedings of EMNLP-IJCNLP 2019* (pp. 5154–5163). <https://doi.org/10.18653/v1/D19-1519>
    - Wilkinson, M. D. ve diğ. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018. <https://doi.org/10.1038/sdata.2016.18>
    - Yadav, C., & Bottou, L. (2019). Cold case: The lost MNIST digits. *Advances in Neural Information Processing Systems, 32*. <https://doi.org/10.48550/arXiv.1905.10498>
    - Yang, K., Qinami, K., Fei-Fei, L., Deng, J., & Russakovsky, O. (2020). Towards fairer datasets: Filtering and balancing the distribution of the people subtree in the ImageNet hierarchy. In *Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency* (pp. 547–558). <https://doi.org/10.1145/3351095.3375709>
