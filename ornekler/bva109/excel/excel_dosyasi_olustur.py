"""BVA109 · Excel çalışma kitabını üretir: ornekler/bva109/excel/fiyat_optimizasyonu.xlsx

Çalıştırma (depo kök klasöründen):
    python ornekler/bva109/excel/excel_dosyasi_olustur.py
"""

from openpyxl import Workbook
from openpyxl.styles import Font

fiyat = [150, 160, 170, 180, 190, 200, 210, 220]
satis = [520, 495, 470, 440, 420, 390, 365, 340]

wb = Workbook()
ws = wb.active
ws.title = "Model"
ws.append(["Fiyat (p)", "Haftalık satış (q)"])
for p, q in zip(fiyat, satis):
    ws.append([p, q])

ws["D1"], ws["E1"] = "Parametre", "Değer"
ws["D2"], ws["E2"] = "Eğim b  [SLOPE / EĞİM]", "=SLOPE(B2:B9,A2:A9)"
ws["D3"], ws["E3"] = "Sabit a  [INTERCEPT / KESMENOKTASI]", "=INTERCEPT(B2:B9,A2:A9)"
ws["D4"], ws["E4"] = "Birim maliyet c", 80
ws["D5"], ws["E5"] = "En iyi fiyat p* = (b·c − a) / (2b)", "=(E2*E4-E3)/(2*E2)"
ws["D6"], ws["E6"] = "Beklenen satış q(p*)", "=E3+E2*E5"
ws["D7"], ws["E7"] = "Haftalık kâr K(p*)", "=(E5-E4)*E6"
ws["D8"], ws["E8"] = "R² (uyum iyiliği) [RSQ / RKARE]", "=RSQ(B2:B9,A2:A9)"

ws["G1"], ws["H1"], ws["I1"] = "Denenen fiyat", "Tahmini satış", "Kâr"
for i, p in enumerate(range(150, 245, 5), start=2):
    ws[f"G{i}"] = p
    ws[f"H{i}"] = f"=$E$3+$E$2*G{i}"
    ws[f"I{i}"] = f"=(G{i}-$E$4)*H{i}"
son = 1 + len(range(150, 245, 5))
ws["D10"], ws["E10"] = "Tablodaki en yüksek kâr", f"=MAX(I2:I{son})"
ws["D11"], ws["E11"] = "Bu kârı veren fiyat [INDEX+MATCH / İNDİS+KAÇINCI]", f"=INDEX(G2:G{son},MATCH(E10,I2:I{son},0))"

for hucre in ("A1", "B1", "D1", "E1", "G1", "H1", "I1"):
    ws[hucre].font = Font(bold=True)
ws.column_dimensions["D"].width = 46
ws.column_dimensions["E"].width = 14
wb.save("ornekler/bva109/excel/fiyat_optimizasyonu.xlsx")
print("Oluşturuldu: ornekler/bva109/excel/fiyat_optimizasyonu.xlsx")
