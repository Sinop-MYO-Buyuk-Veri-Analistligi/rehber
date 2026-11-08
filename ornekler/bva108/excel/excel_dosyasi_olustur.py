"""BVA108 · Excel tahmin kitabını üretir: ornekler/bva108/excel/satis_tahmini.xlsx

Excel'in FORECAST.ETS (TAHMİN.ETS) fonksiyonu AAA üstel düzeltme modelini kullanır.
Çalıştırma (depo kök klasöründen):  python ornekler/bva108/excel/excel_dosyasi_olustur.py
"""

from datetime import date

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font

gecmis = pd.read_csv("ornekler/veri/aylik_satis.csv")
gercek = pd.read_csv("ornekler/veri/aylik_satis_2026_ilk_ceyrek.csv")

wb = Workbook()
ws = wb.active
ws.title = "Tahmin"
ws.append(["Ay", "Ciro (TL)", "Tahmin (TL)", "%95 aralık ±", "Gerçekleşen (TL)", "Hata %"])
for r in gecmis.itertuples():
    y, a = map(int, r.ay.split("-"))
    ws.append([date(y, a, 1), r.ciro_tl])
for i, r in enumerate(gercek.itertuples()):
    satir = 26 + i
    y, a = map(int, r.ay.split("-"))
    ws.cell(row=satir, column=1, value=date(y, a, 1))
    ws.cell(row=satir, column=3, value=f"=_xlfn.FORECAST.ETS(A{satir},$B$2:$B$25,$A$2:$A$25,12)")
    ws.cell(row=satir, column=4, value=f"=_xlfn.FORECAST.ETS.CONFINT(A{satir},$B$2:$B$25,$A$2:$A$25,0.95,12)")
    ws.cell(row=satir, column=5, value=r.ciro_tl)
    ws.cell(row=satir, column=6, value=f"=ROUND(100*(C{satir}-E{satir})/E{satir},1)")
ws["E30"], ws["F30"] = "MAPE %", "=ROUND(AVERAGE(ABS(F26),ABS(F27),ABS(F28)),1)"
for satir in ws.iter_rows(min_row=2, max_row=28, min_col=1, max_col=1):
    satir[0].number_format = "yyyy-mm"
for satir in ws.iter_rows(min_row=2, max_row=28, min_col=2, max_col=5):
    for h in satir:
        h.number_format = "#,##0"
for h in ws[1]:
    h.font = Font(bold=True)
for sutun, gen in zip("ABCDEF", (10, 14, 14, 14, 16, 8)):
    ws.column_dimensions[sutun].width = gen
wb.save("ornekler/bva108/excel/satis_tahmini.xlsx")
print("Oluşturuldu: ornekler/bva108/excel/satis_tahmini.xlsx")
