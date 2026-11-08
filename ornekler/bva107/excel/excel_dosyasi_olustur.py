"""BVA107 · Excel çalışma kitabını üretir: ornekler/bva107/excel/kanal_sepet_testi.xlsx

Çalıştırma (depo kök klasöründen):
    python ornekler/bva107/excel/excel_dosyasi_olustur.py

Not: Excel 2010 sonrası gelen STDEV.S, T.TEST, CONFIDENCE.T gibi fonksiyonlar dosyaya
"_xlfn." önekiyle yazılmalıdır; Excel açılışta bunları normal adlarıyla gösterir.
Türkçe Excel'de aynı formüller STDSAPMA.S, T.TEST, GÜVENİRLİK.T adlarıyla görünür.
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

df = pd.read_csv("ornekler/bva107/siparis_tutarlari_2025.csv")
mobil = df.loc[df["kanal"] == "Mobil", "tutar"].tolist()
web = df.loc[df["kanal"] == "Web", "tutar"].tolist()

wb = Workbook()
veri = wb.active
veri.title = "Veri"
veri.append(["Mobil", "Web"])
for i in range(max(len(mobil), len(web))):
    veri.append([mobil[i] if i < len(mobil) else None, web[i] if i < len(web) else None])

analiz = wb.create_sheet("Analiz")
kalin = Font(bold=True)
analiz.append(["Ölçü", "Mobil", "Web", "Excel (EN)", "Excel (TR)"])
satirlar = [
    ("Gözlem sayısı (n)", "=COUNT(Veri!A:A)", "=COUNT(Veri!B:B)", "COUNT", "BAĞ_DEĞ_SAY"),
    ("Ortalama (TL)", "=AVERAGE(Veri!A:A)", "=AVERAGE(Veri!B:B)", "AVERAGE", "ORTALAMA"),
    ("Ortanca (TL)", "=MEDIAN(Veri!A:A)", "=MEDIAN(Veri!B:B)", "MEDIAN", "ORTANCA"),
    ("Standart sapma", "=_xlfn.STDEV.S(Veri!A:A)", "=_xlfn.STDEV.S(Veri!B:B)", "STDEV.S", "STDSAPMA.S"),
    ("%95 GA yarı genişliği", "=_xlfn.CONFIDENCE.T(0.05,B5,B2)", "=_xlfn.CONFIDENCE.T(0.05,C5,C2)",
     "CONFIDENCE.T", "GÜVENİRLİK.T"),
    ("%95 GA alt sınır", "=B3-B6", "=C3-C6", "", ""),
    ("%95 GA üst sınır", "=B3+B6", "=C3+C6", "", ""),
]
for s in satirlar:
    analiz.append(list(s))
analiz.append([])
analiz.append(["Welch t-testi p değeri", "=_xlfn.T.TEST(Veri!A:A,Veri!B:B,2,3)", "", "T.TEST(...;2;3)", "T.TEST(...;2;3)"])
analiz.append(["Karar (α = 0,05)", '=IF(B10<0.05,"H0 reddedilir","H0 reddedilemez")', "", "IF", "EĞER"])

for hucre in analiz[1]:
    hucre.font = kalin
    hucre.fill = PatternFill("solid", fgColor="DDE3F7")
analiz.column_dimensions["A"].width = 26
for sutun in "BCDE":
    analiz.column_dimensions[sutun].width = 16
for satir in analiz.iter_rows(min_row=2, max_row=8, min_col=2, max_col=3):
    for hucre in satir:
        hucre.number_format = "#,##0.00"
analiz["B10"].number_format = "0.0000"

wb.move_sheet("Analiz", offset=-1)
wb.save("ornekler/bva107/excel/kanal_sepet_testi.xlsx")
print("Oluşturuldu: ornekler/bva107/excel/kanal_sepet_testi.xlsx")
