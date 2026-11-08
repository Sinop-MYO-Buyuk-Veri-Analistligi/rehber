// BVA103 · Veri temizleme (Power Query M dili — Excel ve Power BI'da çalışır)
// test: atla  (Power Query yalnızca Excel / Power BI içinde çalışır)
//
// Kullanım: Excel > Veri > Veri Al > Diğer Kaynaklardan > Boş Sorgu > Gelişmiş Düzenleyici
// Aşağıdaki kodu yapıştırın ve DosyaYolu değerini kendi bilgisayarınıza göre değiştirin.
// İl adlarını düzeltmek için ayrıca "iller.csv" dosyasını "Iller" adlı ikinci bir sorgu olarak yükleyin.
let
    DosyaYolu = "C:\Rehber\ornekler\veri\musteriler_ham.csv",
    Kaynak = Csv.Document(File.Contents(DosyaYolu), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Basliklar = Table.PromoteHeaders(Kaynak, [PromoteAllScalars = true]),

    // 1) Kopya satırları sil
    KopyaSiz = Table.Distinct(Basliklar),

    // 2) İl adlarının başındaki/sonundaki boşlukları temizle
    IlKirpildi = Table.TransformColumns(KopyaSiz, {{"sehir", Text.Trim, type text}}),

    // 3) Yaşı sayıya çevir; sayı olmayan veya 18-100 dışındaki değerleri boş (null) yap
    YasSayi = Table.TransformColumns(IlKirpildi, {{"yas", each try Number.From(_, "en-US") otherwise null, type nullable number}}),
    YasGecerli = Table.ReplaceValue(YasSayi, each [yas], each if [yas] = null or [yas] < 18 or [yas] > 100 then null else [yas],
                                    Replacer.ReplaceValue, {"yas"}),

    // 4) İki farklı tarih biçimini (2025-03-14 ve 14.03.2025) tek tarihe çevir
    TarihDuzgun = Table.TransformColumns(YasGecerli, {{"kayit_tarihi",
        each try Date.FromText(_, [Format = "yyyy-MM-dd"]) otherwise Date.FromText(_, [Format = "dd.MM.yyyy"]), type date}}),

    // 5) İl adlarını resmi listeyle bulanık (fuzzy) eşleştir: büyük-küçük harf ve yazım farklarını tolere eder
    Eslesme = Table.FuzzyNestedJoin(TarihDuzgun, {"sehir"}, Iller, {"il"}, "IlTablosu", JoinKind.LeftOuter,
                                    [IgnoreCase = true, IgnoreSpace = true, Threshold = 0.75]),
    IlAc = Table.ExpandTableColumn(Eslesme, "IlTablosu", {"il", "bolge"}, {"il_duzeltilmis", "bolge"}),
    Sonuc = Table.RemoveColumns(IlAc, {"sehir"})
in
    Sonuc
