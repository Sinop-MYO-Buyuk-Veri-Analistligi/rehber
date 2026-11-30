---
title: BVA101 Programlama Temelleri
description: Değişken, koşul, döngü, fonksiyon ve dosya okuma; aynı problem Python, R ve JavaScript ile.
---

# BVA101 · Programlama Temelleri

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Zorunlu</span><span>4 AKTS</span><span>Python · R · JavaScript</span></div>

- Değişken, koşul, döngü ve fonksiyon: her dilde aynı yapı taşları.
- **Uygulama:** satış kanallarının iade oranı Python, R ve JavaScript ile.
- Bir dili iyi öğrenen ötekine hızla geçer; kopya kağıdı üç dili yan yana gösterir.

<p class="pc">Program çıktılarına katkı: PÇ1, PÇ4, PÇ5 · ardından PÇ3, PÇ11, PÇ12</p>
</div>

## Ders neyi öğretir?

??? info "Devamını oku"

    Programlama, bilgisayara bir işi **adım adım ve hatasız** anlatma sanatıdır. Dil değişse de temel yapı taşları aynıdır:

    | Yapı taşı | Ne işe yarar? | Günlük hayattan benzetme |
    |---|---|---|
    | **Değişken** (variable) | Bir değeri isimle saklar | Üzerine etiket yapıştırılmış kutu |
    | **Veri tipi** (data type) | Değerin türünü belirler: sayı, metin, mantıksal | Kutunun içine ne konabileceği |
    | **Koşul** (if/else) | Duruma göre farklı yol seçer | "Yağmur yağıyorsa şemsiye al" |
    | **Döngü** (for/while) | Aynı işi tekrar eder | Sınav kâğıtlarını tek tek okumak |
    | **Fonksiyon** (function) | Bir işi paketleyip tekrar kullanılır kılar | Yemek tarifi |
    | **Liste / sözlük** (list / dictionary) | Çok sayıda değeri düzenli tutar | Telefon rehberi |
    | **Dosya okuma-yazma** (file I/O) | Veriyi diskten alır, sonucu kaydeder | Defterden okuyup deftere yazmak |
    | **Hata yönetimi** (exception handling) | Beklenmedik durumda programın çökmesini önler | Yedek plan |

    Bir **algoritma**, problemi çözen adımların dilden bağımsız tarifidir. Programlama dili ise bu tarifi bilgisayarın anlayacağı biçimde yazmanızı sağlar. Bu yüzden derste öğrendiğiniz mantık, yeni bir dili öğrenirken de işinize yarar. Değişen çoğunlukla yazım kuralıdır (sözdizimi, *syntax*).

    !!! note "Veri analisti neden programlama öğrenir?"
        Excel'de elle 5 dakika süren bir rapor ayda bir hazırlanıyorsa sorun yoktur. Ama aynı rapor her gün, 30 şube için ve milyonlarca satırla hazırlanıyorsa iş **otomasyon** ister. Programlama tekrarlanan işi bir kez yazıp sonsuza kadar çalıştırmanızı, sonucu da **yeniden üretilebilir** (*reproducible*) kılmanızı sağlar.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Gerçek iş örneği | Tipik rol |
    |---|---|---|
    | Bankacılık | Günlük kredi kartı işlemlerinden şüpheli harcama raporunu otomatik üretmek | Veri analisti, raporlama uzmanı |
    | E-ticaret | Kampanya sonrası kanal bazında iade ve sepet tutarı özetini her sabah e-postayla göndermek | Veri analisti, iş zekâsı uzmanı |
    | Enerji | Sayaç verisini 15 dakikalık dilimlerde okuyup eksik ölçümleri işaretlemek | Veri yöneticisi |
    | Sağlık | Hastane bilgi sisteminden alınan randevu verisinden bekleme süresi raporu | Raporlama uzmanı |
    | Üretim | Makine sensörlerinden gelen sıcaklık eşiği aşımlarını tespit etmek | Veri analisti |
    | Lojistik | Kargo teslim sürelerini il bazında hesaplayıp gecikmeleri listelemek | Veri tabanı sorumlusu |

    Bu rollerin tamamı Bologna bilgi paketinde programın mezun profili olarak sayılmaktadır (veri analisti, iş zekâsı uzmanı, veri yöneticisi, raporlama uzmanı, veri tabanı sorumlusu).

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (17 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Sözdizimi | Syntax | Dilin yazım kuralları |
    | Değişken | Variable | Değer saklayan isim |
    | Tam sayı / ondalıklı sayı | Integer / Float | Sayı tipleri |
    | Metin (karakter dizisi) | String | Tırnak içindeki yazı |
    | Mantıksal değer | Boolean | Doğru/yanlış |
    | Koşul ifadesi | Conditional | if / else |
    | Döngü | Loop | for, while |
    | Fonksiyon | Function | Tekrar kullanılabilir kod bloğu |
    | Parametre / argüman | Parameter / Argument | Fonksiyona verilen girdi |
    | Dönüş değeri | Return value | Fonksiyonun çıktısı |
    | Liste / dizi | List / Array | Sıralı değerler |
    | Sözlük | Dictionary (map) | Anahtar–değer çiftleri |
    | Hata ayıklama | Debugging | Hatayı bulup düzeltme |
    | İstisna | Exception | Çalışma sırasında oluşan hata |
    | Kütüphane / paket | Library / Package | Hazır kod koleksiyonu |
    | Yorum satırı | Comment | Kodu açıklayan, çalışmayan satır |
    | Sürüm kontrolü | Version control | Kod değişikliklerinin kaydı (Git) |

## Uygulama: aynı problem, üç dil

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva101_kanal_iade_orani.ipynb) Python örneğini tarayıcıda çalıştırın: [`kanal_iade_orani`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva101_kanal_iade_orani.ipynb)

!!! question "Problem"
    [Ortak veri setindeki](../../baslarken/ortak-veri-seti.md) `siparisler.csv` dosyasını okuyun. **Her satış kanalı** (Mobil, Web, Pazaryeri) için sipariş sayısını, iade edilen sipariş sayısını ve iade oranını hesaplayın. İade oranı **%10 ve üzeri** olan kanalların yanına "DİKKAT" yazdırın.

    Bilerek **hazır analiz kütüphanesi kullanmıyoruz**. Amaç değişken, koşul, döngü, fonksiyon ve sözlük kavramlarını üç dilde yan yana görmek.

=== "Python"

    ```python
    --8<-- "ornekler/bva101/python/kanal_iade_orani.py"
    ```

=== "R"

    ```r
    --8<-- "ornekler/bva101/r/kanal_iade_orani.R"
    ```

=== "JavaScript"

    ```javascript
    --8<-- "ornekler/bva101/javascript/kanal_iade_orani.js"
    ```

**Üç programın da ürettiği çıktı** (test edildi):

```text
Kanal       Sipariş   İade    Oran
Mobil          5252    517    9.8%
Pazaryeri      2791    291   10.4%  <- DİKKAT
Web            3060    298    9.7%
TOPLAM        11103   1106   10.0%
```

??? tip "Kendiniz deneyin"
    1. Eşiği `0.098` yapın; hangi kanallar uyarı alıyor?
    2. Aynı hesabı **ödeme yöntemine** (`odeme_yontemi`) göre yapın. Kapıda ödemede iade oranı farklı mı?
    3. Python sürümünü `pandas` ile tek satıra indirin: `df.groupby("kanal")["iade"].agg(["count", "sum", "mean"])`. Aynı işi R'da `aggregate()` ile yapın.

??? info "Neden bu üç dil?"

    - **Python:** Veri analizi, makine öğrenmesi ve otomasyonda sektörün ortak dili. Stack Overflow 2025 anketinde geliştiricilerin %57,9'u Python kullanıyor ve dil yapay zekâ projelerinde öne çıkıyor. Programın ders içeriğinde de Python ve R ile veri madenciliği yer alıyor.
    - **R:** İstatistik, akademik araştırma, ilaç, sigorta ve risk analizinde güçlü. İstatistik bölümü bünyesindeki bu programda R, ileri derslerde (veri madenciliği, sosyal ağ analizi) tekrar karşınıza çıkacak.
    - **JavaScript:** Dünyada en çok kullanılan dil (%66). Web tabanlı panoların (dashboard) ve etkileşimli grafiklerin (D3.js, Chart.js) arkasında JavaScript vardır. Ayrıca kurulum gerektirmeden her tarayıcıda çalışır.

    Seçim ölçütlerinin ayrıntısı için [Araç Seçimi ve Gerekçeler](../../kaynaklar/platform-secimi.md) sayfasına bakın.

??? info "Üç dilin karşılaştırması"

    | | Python | R | JavaScript |
    |---|---|---|---|
    | Güçlü olduğu alan | Genel amaçlı, veri bilimi, YZ, otomasyon | İstatistik, akademik analiz, görselleştirme | Web, etkileşimli arayüz, sunucu (Node.js) |
    | Öğrenme eğrisi | Kolay, okunaklı | İstatistikçiler için doğal, programcılar için alışılmadık | Orta; tarayıcı ortamı tuhaflıklar içerir |
    | Tipik geliştirme ortamı | Jupyter, VS Code | RStudio, Positron | Tarayıcı, VS Code |
    | Paket deposu | PyPI (`pip`) | CRAN (`install.packages`) | npm |
    | İndeks başlangıcı | 0 | **1** | 0 |

    !!! warning "Sık yapılan hata: indeks başlangıcı"
        Python ve JavaScript'te ilk eleman `liste[0]`, R'da `vektor[1]`'dir. Dil değiştirirken en sık karşılaşılan hata budur.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Yapay zekâ destekli kodlama:** GitHub Copilot, Cursor, Claude Code ve Gemini Code Assist gibi araçlar artık günlük iş akışının parçası. GitHub'ın 2025 Octoverse raporuna göre yapay zekâ ile yazılan kod, tip güvenliği sağlayan dillere ilgiyi artırdı ve **TypeScript** GitHub'da en çok kullanılan dil oldu. Bu araçlar hızı artırır ama **ürettikleri kodu okuyup doğrulamak sizin sorumluluğunuzdadır**. Temel programlama bilgisi bu yüzden daha da önemli hâle geldi.
    - **Araştırma bulgusu:** GitHub Copilot ile yapılan kontrollü bir deneyde, araç kullanan geliştiriciler bir görevi ortalama **%55,8 daha hızlı** tamamladı (Peng ve diğ., 2023). Eğitim araştırmaları ise yeni başlayanların, ürettirdikleri kodu anlamadan kullanmasının öğrenmeyi zayıflattığı uyarısında bulunuyor (Becker ve diğ., 2023; Prather ve diğ., 2023).
    - **Python ekosistemi:** `uv` gibi çok hızlı paket yöneticileri, Python 3.13 ile gelen deneysel GIL'siz (*free-threaded*) çalışma ve tip ipuçlarının (*type hints*) yaygınlaşması öne çıkıyor.
    - **R ekosistemi:** Posit firmasının Python ve R'ı aynı arayüzde destekleyen yeni geliştirme ortamı **Positron** yaygınlaşıyor.
    - **Not defteri (notebook) kültürü:** Jupyter, Google Colab ve VS Code not defterleri, kodu açıklama ve grafikle birlikte paylaşmanın standart yolu oldu.

## Kariyer araçları

### Kopya kağıdı: aynı işlem üç dilde

| İşlem | Python | R | JavaScript |
|---|---|---|---|
| Değişken | `x = 5` | `x <- 5` | `let x = 5;` |
| Ekrana yaz | `print(x)` | `print(x)` veya `cat(x)` | `console.log(x)` |
| Koşul | `if x > 3:` ... `else:` | `if (x > 3) {...} else {...}` | `if (x > 3) {...} else {...}` |
| For döngüsü | `for i in range(5):` | `for (i in 1:5) {...}` | `for (let i = 0; i < 5; i++) {...}` |
| Fonksiyon | `def topla(a, b): return a + b` | `topla <- function(a, b) a + b` | `function topla(a, b) { return a + b; }` |
| Liste | `[1, 2, 3]` | `c(1, 2, 3)` | `[1, 2, 3]` |
| Sözlük | `{"il": "Sinop"}` | `list(il = "Sinop")` | `{il: "Sinop"}` |
| Uzunluk | `len(liste)` | `length(v)` | `dizi.length` |
| CSV oku | `pd.read_csv("a.csv")` | `read.csv("a.csv")` | `fs.readFileSync(...)` + ayrıştırma |
| Paket yükle | `import pandas as pd` | `library(dplyr)` | `const fs = require("fs")` |
| Hata yakala | `try: ... except ValueError:` | `tryCatch(..., error = function(e) ...)` | `try {...} catch (e) {...}` |

??? question "Mülakat soruları"

    ??? question "Liste (list) ile demet (tuple) arasındaki fark nedir? (Python)"
        Liste değiştirilebilir (*mutable*), demet değiştirilemez (*immutable*). Değişmemesi gereken değerler (koordinat, sabit ayarlar) için demet kullanılır; demetler sözlük anahtarı olabilir, listeler olamaz.

    ??? question "Bir fonksiyon neden 'yan etki' (side effect) içermemeli?"
        Yan etkisiz (saf, *pure*) fonksiyon aynı girdiye hep aynı çıktıyı verir ve dışarıdaki değişkenleri değiştirmez. Böyle fonksiyonları test etmek, yeniden kullanmak ve paralel çalıştırmak kolaydır. Veri işleme adımlarını saf fonksiyonlar olarak yazmak raporların yeniden üretilebilirliğini artırır.

    ??? question "`==` ile `is` (Python) ya da `==` ile `===` (JavaScript) farkı nedir?"
        Python'da `==` değer eşitliğini, `is` aynı nesne olup olmadığını sınar. JavaScript'te `==` tip dönüşümü yaparak karşılaştırır (`"1" == 1` doğrudur), `===` ise tip dönüşümü yapmaz (`"1" === 1` yanlıştır). Güvenli kod için JavaScript'te `===` tercih edilir.

    ??? question "Bir CSV dosyasını satır satır okumak ile tamamını belleğe almak arasındaki fark nedir?"
        Satır satır okumak (akış, *streaming*) bellek kullanımını sabit tutar ve bellekten büyük dosyalarda zorunludur. Tamamını okumak ise küçük dosyalarda daha hızlı ve pratiktir. Büyük veride bu fikir Spark ve DuckDB gibi araçların temelini oluşturur ([BVA106](../2-yariyil/bva106-buyuk-veri-teknolojileri.md)).

    ??? question "Kodunuzda hata çıktığında hangi adımları izlersiniz?"
        1) Hata mesajını sonuna kadar okurum (son satır genellikle asıl hatadır). 2) Hatayı küçük ve tekrarlanabilir bir örneğe indiririm. 3) Değişkenlerin ara değerlerini yazdırır veya hata ayıklayıcı (*debugger*) kullanırım. 4) Resmi dokümantasyona bakarım. 5) Çözümü bulunca neden olduğunu bir yorum satırı veya test ile kayıt altına alırım.

??? note "Ücretsiz eğitim ve sertifika fırsatları"

    - **Python Institute PCEP** (giriş seviyesi Python sertifikası) ve ücretsiz hazırlık kursları.
    - **BTK Akademi** ve **Turkcell Geleceği Yazanlar**: Türkçe, ücretsiz Python ve programlamaya giriş eğitimleri.
    - **freeCodeCamp**: JavaScript ve Python için ücretsiz sertifika programları.
    - Ayrıntılı liste: [Sertifikalar](../../kariyer/sertifikalar.md).

??? note "Portfolyo projesi önerisi"

    > **"Günlük Satış Özeti Botu":** `siparisler.csv` dosyasını okuyup kanal, ödeme yöntemi ve il bazında özet çıkaran, sonucu tarihli bir metin dosyasına yazan bir program yazın. GitHub'a yükleyin; `README` dosyasında nasıl çalıştırıldığını ve örnek çıktıyı gösterin. Bonus: Aynı programı R veya JavaScript ile de yazıp performanslarını karşılaştırın.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (14)"

    **Akademik ve ders kitapları**

    - Downey, A. B. (2024). *Think Python* (3. baskı). O'Reilly. Ücretsiz çevrim içi sürüm: <https://allendowney.github.io/ThinkPython/>
    - Matthes, E. (2023). *Python Crash Course* (3. baskı). No Starch Press.
    - Wickham, H., Çetinkaya-Rundel, M. ve Grolemund, G. (2023). *R for Data Science* (2. baskı). O'Reilly. Ücretsiz: <https://r4ds.hadley.nz/>
    - Haverbeke, M. (2024). *Eloquent JavaScript* (4. baskı). No Starch Press. Ücretsiz: <https://eloquentjavascript.net/>
    - Becker, B. A., Denny, P., Finnie-Ansley, J., Luxton-Reilly, A., Prather, J. ve Santos, E. A. (2023). Programming Is Hard – Or at Least It Used to Be: Educational Opportunities and Challenges of AI Code Generation. *SIGCSE 2023*. <https://doi.org/10.1145/3545945.3569759>
    - Prather, J. ve diğ. (2023). The Robots Are Here: Navigating the Generative AI Revolution in Computing Education. *ITiCSE Working Group Reports*. <https://doi.org/10.1145/3623762.3633499>
    - Peng, S., Kalliamvakou, E., Cihon, P. ve Demirer, M. (2023). The Impact of AI on Developer Productivity: Evidence from GitHub Copilot. arXiv:2302.06590. <https://arxiv.org/abs/2302.06590>

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - Stack Overflow (2025). *Developer Survey 2025 — Technology*. <https://survey.stackoverflow.co/2025/technology/>
    - GitHub (2025). *Octoverse 2025*. <https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/>
    - Python Yazılım Vakfı. *The Python Tutorial* (güncel sürüm). <https://docs.python.org/3/tutorial/>
    - Mozilla. *MDN JavaScript Guide*. <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide>
    - R Core Team. *An Introduction to R*. <https://cran.r-project.org/doc/manuals/r-release/R-intro.html>

    **Uygulayıcı deneyimi**

    - Sweigart, A. (2019). *Automate the Boring Stuff with Python* (2. baskı). No Starch Press. Ücretsiz: <https://automatetheboringstuff.com/>
    - Bryan, J., Hester, J., Pileggi, S. ve Aja, E. D. *What They Forgot to Teach You About R* (çevrim içi kitap, sürekli güncellenir). Ücretsiz: <https://rstats.wtf/>
