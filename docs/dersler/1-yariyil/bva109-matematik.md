---
title: BVA109 Matematik
description: Fonksiyonlar, türev, matrisler ve en küçük kareler; kârı en büyükleyen fiyat problemi Python, Excel ve MATLAB/Octave ile.
---

# BVA109 · Matematik

<div class="kisaca" markdown>
<div class="etiketler"><span class="ana">1. yarıyıl · Zorunlu</span><span>3 AKTS</span><span>Python (NumPy, SymPy) · Excel · MATLAB / GNU Octave</span></div>

- Fonksiyon, türev, matris ve en küçük kareler: veri işinde gerçekten kullanılanlar.
- **Uygulama:** kârı en büyükleyen fiyatı Python, Excel ve Octave ile bul.
- Makine öğrenmesinin arkasındaki matematiği sade örneklerle gör.

<p class="pc">Program çıktılarına katkı: PÇ4, PÇ14</p>
</div>

## Ders neyi öğretir?

Makine öğrenmesi ve istatistiğin arkasında üç matematik alanı vardır:

| Alan | Temel fikir | Veri işindeki karşılığı |
|---|---|---|
| **Fonksiyonlar** | Bir girdiyi bir çıktıya eşleyen kural | Talep = f(fiyat), maliyet fonksiyonu |
| **Türev (değişim oranı)** | Girdi biraz artınca çıktı ne kadar değişir? | Optimizasyon, makine öğrenmesinde gradyan inişi |
| **Doğrusal cebir (vektör ve matris)** | Çok sayıda sayıyı tek nesne olarak işlemek | Veri tablosu = matris, regresyon, gömmeler (embeddings) |

??? info "Devamını oku"

    **Türev = 0 kuralı:** Bir fonksiyon tepe (en büyük) veya çukur (en küçük) noktasında yatay olur, yani eğimi sıfırdır. İkinci türev negatifse nokta tepedir. Kârı en büyükleyen fiyattan sinir ağlarının eğitimine kadar bütün **optimizasyon** problemlerinin temeli bu fikirdir.

    **En küçük kareler:** Gözlem noktalarına en iyi uyan doğruyu, hataların karelerinin toplamını en küçük yapacak biçimde bulur. Matris diliyle çözümü:

    $$\hat\beta = (X^\top X)^{-1} X^\top y$$

    Bu formül, Excel'deki eğilim çizgisinin, `SLOPE` fonksiyonunun ve doğrusal regresyonun arkasındaki hesaptır.

## Sektörde nerede kullanılır?

??? example "Sektörlerden 6 örnek"

    | Sektör | Problem | Matematik |
    |---|---|---|
    | Perakende | Kârı en büyükleyen fiyat, indirim oranı | Fonksiyon, türev |
    | Finans | Faiz, bileşik getiri, kredi taksiti | Üstel fonksiyon, diziler |
    | Lojistik | En düşük maliyetli dağıtım planı | Doğrusal programlama |
    | Enerji | Tüketim eğrisinin eğimi ve tepe yükü | Türev, integral |
    | Yapay zekâ | Modelin hatasını en küçükleyen ağırlıklar | Gradyan (çok değişkenli türev), matrisler |
    | Öneri sistemleri | Benzer ürün bulma | Vektörler, kosinüs benzerliği |

## Temel kavramlar sözlüğü

??? abstract "Sözlüğü aç (12 terim)"

    | Türkçe | İngilizce | Kısa açıklama |
    |---|---|---|
    | Fonksiyon | Function | Girdi → çıktı kuralı |
    | Eğim | Slope | Doğrunun dikliği |
    | Türev | Derivative | Anlık değişim oranı |
    | Kısmi türev / gradyan | Partial derivative / gradient | Çok değişkenli değişim oranı |
    | Ekstremum (en büyük / en küçük) | Maximum / minimum | Fonksiyonun tepe / çukur noktası |
    | Vektör / matris | Vector / matrix | Sayı dizisi / sayı tablosu |
    | Matris çarpımı | Matrix multiplication | Satır × sütun toplamları |
    | Ters matris | Inverse matrix | Çarpınca birim matris veren matris |
    | Devrik (transpoz) | Transpose | Satır ve sütunların yer değiştirmesi |
    | En küçük kareler | Least squares | Hata karelerini en küçükleyen uyum |
    | Doğrusal programlama | Linear programming | Kısıtlar altında en iyi çözüm |
    | Logaritma / üstel | Logarithm / exponential | Büyüme ve ölçek dönüşümleri |

## Uygulama: aynı problem, üç araç

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva109_fiyat_optimizasyonu.ipynb) Python örneğini tarayıcıda çalıştırın: [`fiyat_optimizasyonu`](https://colab.research.google.com/github/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/blob/main/notebooks/bva109_fiyat_optimizasyonu.ipynb)

!!! question "Problem"
    Karadeniz Ticaret, "Fındık Ezmesi 350 g" ürünü için 8 hafta boyunca farklı fiyatlar denedi (varsayımsal deney):

    | Fiyat (TL) | 150 | 160 | 170 | 180 | 190 | 200 | 210 | 220 |
    |---|---|---|---|---|---|---|---|---|
    | Haftalık satış (adet) | 520 | 495 | 470 | 440 | 420 | 390 | 365 | 340 |

    Birim maliyet 80 TL'dir.

    1. Doğrusal talep fonksiyonunu **q(p) = a + b·p** en küçük kareler yöntemiyle bulun.
    2. Kâr fonksiyonunu yazın: **K(p) = (p − 80) · q(p)**.
    3. **K′(p) = 0** koşuluyla kârı en büyükleyen fiyatı bulun ve ikinci türevle doğrulayın.

    Elle çözüm: K′(p) = a + 2bp − bc = 0 → **p\* = (b·c − a) / (2b)**

=== "Python (NumPy + SymPy)"

    ```python
    --8<-- "ornekler/bva109/python/fiyat_optimizasyonu.py"
    ```

=== "Excel"

    Hazır dosya: [`ornekler/bva109/excel/fiyat_optimizasyonu.xlsx`](https://github.com/Sinop-MYO-Buyuk-Veri-Analistligi/rehber/raw/main/ornekler/bva109/excel/fiyat_optimizasyonu.xlsx)

    | Hücre | Formül (EN) | Türkçe Excel |
    |---|---|---|
    | E2 (b) | `=SLOPE(B2:B9;A2:A9)` | `=EĞİM(B2:B9;A2:A9)` |
    | E3 (a) | `=INTERCEPT(B2:B9;A2:A9)` | `=KESMENOKTASI(B2:B9;A2:A9)` |
    | E5 (p\*) | `=(E2*E4-E3)/(2*E2)` | aynı |
    | E8 (R²) | `=RSQ(B2:B9;A2:A9)` | `=RKARE(B2:B9;A2:A9)` |
    | E11 | `=INDEX(G2:G20;MATCH(E10;I2:I20;0))` | `=İNDİS(G2:G20;KAÇINCI(E10;I2:I20;0))` |

    **Çözücü (Solver) ile sayısal çözüm:** *Veri > Çözücü*. Hedef: kâr hücresi, **En Büyük**. Değişken hücre: fiyat. Kısıt: fiyat ≥ maliyet. Çözücü eklentisi *Dosya > Seçenekler > Eklentiler* bölümünden etkinleştirilir.

    Formüller LibreOffice ile yeniden hesaplatılarak doğrulandı. Çalışma kitabını üreten betik:

    ```python
    --8<-- "ornekler/bva109/excel/excel_dosyasi_olustur.py"
    ```

=== "MATLAB / GNU Octave"

    ```matlab
    --8<-- "ornekler/bva109/octave/fiyat_optimizasyonu.m"
    ```

**Sonuç** (üç araç aynı değerleri verdi):

```text
Talep fonksiyonu: q(p) = 907.92 + (-2.5833) * p      R² = 0,9993
En iyi fiyat p* = 215.73 TL  (K''(p) = -5.1667 < 0 → en büyük nokta)
Beklenen satış q(p*) = 350.6 adet/hafta, kâr ≈ 47.589 TL/hafta
```

!!! warning "Modelin sınırı: dış değer biçme (extrapolation)"
    Bulunan fiyat (215,73 TL), denenen aralığın (150–220 TL) içinde olduğu için güvenilirdir. Maliyet 95 TL olsaydı en iyi fiyat 223 TL çıkardı. Bu değer hiç denenmemiş bir bölgededir ve talep orada doğrusal davranmayabilir. **Model, ancak verinin geldiği aralıkta güvenilirdir.**

??? tip "Kendiniz deneyin"
    1. Birim maliyeti 70, 90 ve 110 TL yapın. En iyi fiyat nasıl değişiyor? Formülden de görebilirsiniz: maliyetteki 1 TL artış fiyatı 0,5 TL artırır.
    2. Talebi üstel bir modelle deneyin: q = a·e^(b·p). Logaritma alarak yine doğrusal en küçük karelerle çözün.
    3. NumPy'da `X.T @ X` matrisini yazdırın ve tersinin `np.linalg.inv` ile nasıl hesaplandığını inceleyin.

??? info "Neden bu üç araç?"

    - **Python (NumPy, SymPy):** Sayısal hesap (NumPy) ve sembolik türev (SymPy) bir arada. Makine öğrenmesi kütüphanelerinin dili.
    - **Excel:** İşletmelerde fiyat ve bütçe modellerinin büyük çoğunluğu Excel'de kurulur. Çözücü eklentisi optimizasyonu kod yazmadan yapar.
    - **MATLAB / GNU Octave:** Mühendislik, finans ve akademide matris hesabının standart dili. Ücretsiz ve büyük ölçüde uyumlu **GNU Octave** ile lisans olmadan çalışabilirsiniz. Üniversitelerin çoğu MATLAB kampüs lisansı da sağlar.

## Güncel eğilimler (2024–2026)

??? tip "Eğilimleri oku"

    - **Gömmeler (embeddings):** Büyük dil modelleri kelimeleri ve belgeleri yüzlerce boyutlu **vektörlere** çevirir. "Anlamca benzer" belge aramak, iki vektör arasındaki açıyı (kosinüs benzerliği) hesaplamaktır. Doğrusal cebir yapay zekâ çağının ortak dili oldu.
    - **Otomatik türev (autodiff):** PyTorch, TensorFlow ve JAX, milyarlarca parametreli modellerin türevini otomatik hesaplar ([BVA213](../3-yariyil/bva213-derin-ogrenmenin-temelleri.md)). Bu derste elle yaptığınız türev işleminin büyük ölçekli hâlidir.
    - **Yapay zekâ ile matematik:** Dil modelleri matematik problemlerinde hızla gelişse de hâlâ hata yapabiliyor. Sonucu **sayısal olarak doğrulamak** (bu örnekteki gibi formülü bir de `fminsearch` ile kontrol etmek) iyi bir alışkanlıktır.

## Kariyer araçları

### Kopya kağıdı

| İşlem | NumPy | Excel | MATLAB/Octave |
|---|---|---|---|
| Matris çarpımı | `A @ B` | `=MMULT(A;B)` / `=DÇARP(A;B)` | `A * B` |
| Eleman eleman çarpım | `A * B` | `=A1*B1` | `A .* B` |
| Devrik | `A.T` | `=TRANSPOSE(A)` / `=DEVRİK_DÖNÜŞÜM(A)` | `A'` |
| Ters matris | `np.linalg.inv(A)` | `=MINVERSE(A)` / `=DİZEY_TERS(A)` | `inv(A)` |
| Doğrusal denklem Ax = b | `np.linalg.solve(A, b)` | `=MMULT(MINVERSE(A);b)` | `A \ b` |
| Doğru uydurma | `np.polyfit(x, y, 1)` | `=SLOPE`, `=INTERCEPT` / `=EĞİM`, `=KESMENOKTASI` | `polyfit(x, y, 1)` |
| Sembolik türev | `sympy.diff(f, x)` | — | `diff(f, x)` (Symbolic paketi) |

??? question "Mülakat soruları"

    ??? question "Gradyan inişi (gradient descent) nedir? Türevle ilişkisi ne?"
        Bir hata fonksiyonunu en küçüklemek için, türevin (gradyanın) gösterdiği yönün tersine küçük adımlar atan yöntemdir. Türev "yokuş hangi yönde?" sorusunu yanıtlar, biz de aşağı doğru ilerleriz. Makine öğrenmesi modellerinin çoğu bu yolla eğitilir.

    ??? question "Ters matrisi doğrudan hesaplamak neden çoğu zaman önerilmez?"
        Sayısal olarak kararsız ve yavaştır. Pratikte `np.linalg.solve`, `lstsq` veya MATLAB'daki `\` operatörü gibi ayrıştırmaya (QR, Cholesky) dayalı yöntemler daha doğru ve hızlıdır. Bu örnekte ters matris, formülü öğretmek için kullanıldı ve `lstsq` ile kontrol edildi.

    ??? question "Logaritmik ölçek ne zaman kullanılır?"
        Değerler birkaç büyüklük mertebesine yayıldığında (gelir, takipçi sayısı) veya çarpımsal büyümeyi (enflasyon, bileşik faiz) incelerken. Logaritma, çarpımsal ilişkileri toplamsal hâle getirir.

??? note "Ücretsiz kaynaklar"

    - **3Blue1Brown — Essence of Linear Algebra / Calculus** video serileri: görsel sezgi için.
    - **Khan Academy** — Türkçe matematik içerikleri.
    - **Imperial College — Mathematics for Machine Learning** (Coursera, ücretsiz izlenebilir).

??? note "Portfolyo projesi önerisi"

    > **"Fiyat Esnekliği Analizi":** Ortak veri setinde enflasyon etkisini çıkardıktan sonra (reel fiyat) ürün kategorilerinin fiyat-satış ilişkisini inceleyin. Logaritmik model ile esnekliği hesaplayın ve sonuçları bir Excel modeli olarak sunun.

## Kaynaklar (2016–2026)

??? quote "Kaynakları göster (9)"

    **Akademik ve ders kitapları**

    - Deisenroth, M. P., Faisal, A. A. ve Ong, C. S. (2020). *Mathematics for Machine Learning*. Cambridge University Press. Ücretsiz: <https://mml-book.github.io/>
    - Boyd, S. ve Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. Ücretsiz: <https://web.stanford.edu/~boyd/vmls/>
    - Strang, G. (2016). *Introduction to Linear Algebra* (5. baskı). Wellesley-Cambridge Press.
    - Strang, G. (2019). *Linear Algebra and Learning from Data*. Wellesley-Cambridge Press.

    **Sektörel kaynaklar ve resmi dokümantasyon**

    - NumPy. *Linear algebra (numpy.linalg)*. <https://numpy.org/doc/stable/reference/routines.linalg.html>
    - SymPy. *Calculus*. <https://docs.sympy.org/latest/tutorials/intro-tutorial/calculus.html>
    - GNU Octave. *Kullanım kılavuzu*. <https://docs.octave.org/latest/>
    - Microsoft. *Çözücü ile problem tanımlama ve çözme*. <https://support.microsoft.com/en-us/office/define-and-solve-a-problem-by-using-solver-5d1a388f-079d-43ac-a7eb-f63e45925040>

    **Uygulayıcı deneyimi**

    - Sanderson, G. (2016). *Essence of Linear Algebra* [Video serisi]. 3Blue1Brown. <https://www.3blue1brown.com/topics/linear-algebra>
