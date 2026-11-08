"""BVA113 · "2025 4. çeyrek satış raporu" çalışma kitabını üretir.

Çıktı: ornekler/bva113/ceyrek_satis_raporu.xlsx
Kitap Excel, Google E-Tablolar ve LibreOffice Calc'ta açılır. Formüller:
XLOOKUP (ürün kategorisi), SUMIFS (ay x kategori özeti), pay yüzdesi,
koşullu biçimlendirme (renk skalası) ve sütun grafiği.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva113/rapor_dosyasi_olustur.py            # XLOOKUP ile
    python ornekler/bva113/rapor_dosyasi_olustur.py --uyumlu   # INDEX+MATCH ile (eski sürümler için)
"""

import sys

import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Font, PatternFill

UYUMLU = "--uyumlu" in sys.argv
CIKTI = "ornekler/bva113/ceyrek_satis_raporu" + ("_uyumlu" if UYUMLU else "") + ".xlsx"

kalemler = pd.read_csv("ornekler/veri/siparis_kalemleri.csv")
siparisler = pd.read_csv("ornekler/veri/siparisler.csv")
urunler = pd.read_csv("ornekler/veri/urunler.csv")
df = kalemler.merge(siparisler[["siparis_id", "siparis_tarihi"]], on="siparis_id")
df = df[df["siparis_tarihi"] >= "2025-10-01"].copy()
df["ay"] = df["siparis_tarihi"].str[:7]

wb = Workbook()
baslik = Font(bold=True, color="FFFFFF")
dolgu = PatternFill("solid", fgColor="3F51B5")

# --- Ürünler sayfası (arama tablosu)
ws_u = wb.active
ws_u.title = "Urunler"
ws_u.append(["urun_id", "urun_adi", "kategori"])
for r in urunler.itertuples():
    ws_u.append([r.urun_id, r.urun_adi, r.kategori])

# --- Satışlar sayfası (ham kayıtlar + aranan kategori)
ws_s = wb.create_sheet("Satislar")
ws_s.append(["siparis_id", "tarih", "ay", "urun_id", "adet", "tutar_tl", "kategori"])
for i, r in enumerate(df.itertuples(), start=2):
    if UYUMLU:
        formul = f"=INDEX(Urunler!$C:$C,MATCH(D{i},Urunler!$A:$A,0))"
    else:
        formul = f'=_xlfn.XLOOKUP(D{i},Urunler!$A:$A,Urunler!$C:$C,"Bulunamadı")'
    ws_s.append([r.siparis_id, r.siparis_tarihi, r.ay, r.urun_id, r.adet, r.satir_tutari, formul])
son = len(df) + 1

# --- Rapor sayfası
ws_r = wb.create_sheet("Rapor", 0)
aylar = ["2025-10", "2025-11", "2025-12"]
kategoriler = sorted(urunler["kategori"].unique())
ws_r["A1"] = "Karadeniz Ticaret · 2025 4. Çeyrek Satış Raporu (TL)"
ws_r["A1"].font = Font(bold=True, size=14)
ws_r.append([])
ws_r.append(["Kategori", *aylar, "Çeyrek toplamı", "Pay"])
for hucre in ws_r[3]:
    hucre.font, hucre.fill = baslik, dolgu
for k_no, kategori in enumerate(kategoriler):
    satir = 4 + k_no
    ws_r.cell(row=satir, column=1, value=kategori)
    for a_no in range(len(aylar)):
        sutun = 2 + a_no
        harf = ws_r.cell(row=3, column=sutun).column_letter
        ws_r.cell(row=satir, column=sutun,
                  value=f"=SUMIFS(Satislar!$F$2:$F${son},Satislar!$G$2:$G${son},$A{satir},Satislar!$C$2:$C${son},{harf}$3)")
    ws_r.cell(row=satir, column=5, value=f"=SUM(B{satir}:D{satir})")
    ws_r.cell(row=satir, column=6, value=f"=E{satir}/$E${4 + len(kategoriler)}")
toplam = 4 + len(kategoriler)
ws_r.cell(row=toplam, column=1, value="TOPLAM").font = Font(bold=True)
for sutun in "BCDE":
    ws_r[f"{sutun}{toplam}"] = f"=SUM({sutun}4:{sutun}{toplam - 1})"
    ws_r[f"{sutun}{toplam}"].font = Font(bold=True)
ws_r[f"F{toplam}"] = f"=SUM(F4:F{toplam - 1})"

for satir in ws_r.iter_rows(min_row=4, max_row=toplam, min_col=2, max_col=5):
    for h in satir:
        h.number_format = "#,##0"
for satir in ws_r.iter_rows(min_row=4, max_row=toplam, min_col=6, max_col=6):
    for h in satir:
        h.number_format = "0.0%"
ws_r.conditional_formatting.add(f"B4:D{toplam - 1}", ColorScaleRule(start_type="min", start_color="FFFFFF",
                                                                     end_type="max", end_color="63BE7B"))
ws_r.column_dimensions["A"].width = 20
for sutun in "BCDEF":
    ws_r.column_dimensions[sutun].width = 15
    ws_r[f"{sutun}3"].alignment = Alignment(horizontal="center")

grafik = BarChart()
grafik.title = "Aylara göre kategori cirosu"
grafik.y_axis.title = "TL"
grafik.add_data(Reference(ws_r, min_col=2, max_col=4, min_row=3, max_row=toplam - 1), titles_from_data=True)
grafik.set_categories(Reference(ws_r, min_col=1, min_row=4, max_row=toplam - 1))
grafik.width, grafik.height = 20, 9
ws_r.add_chart(grafik, f"A{toplam + 3}")

wb.save(CIKTI)
print("Oluşturuldu:", CIKTI, "·", len(df), "satış satırı")
