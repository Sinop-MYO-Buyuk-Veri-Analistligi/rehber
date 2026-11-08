"""BVA201 · Kârlılık analizi Excel kitabını üretir: ornekler/bva201/excel/karlilik_analizi.xlsx

Veri sayfasında yardımcı sütunlar formülle hesaplanır; Özet sayfası ÇOKETOPLA ile kurulur.
Çalıştırma (depo kök klasöründen):  python ornekler/bva201/excel/excel_dosyasi_olustur.py
"""

import pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Font

kalem = pd.read_csv("ornekler/veri/siparis_kalemleri.csv")
siparis = pd.read_csv("ornekler/veri/siparisler.csv")
urun = pd.read_csv("ornekler/veri/urunler.csv")
df = (kalem.merge(siparis, on="siparis_id")
          .merge(urun[["urun_id", "kategori", "birim_maliyet_orani"]], on="urun_id"))
df = df[df["siparis_tarihi"].str.startswith("2025")]

wb = Workbook()
ws = wb.active
ws.title = "Veri"
basliklar = ["siparis_id", "kategori", "kanal", "adet", "birim_fiyat", "satir_tutari", "iade",
             "maliyet_orani", "brut_ciro", "indirim_tl", "net_ciro", "maliyet", "brut_kar"]
ws.append(basliklar)
for i, r in enumerate(df.itertuples(), start=2):
    ws.append([r.siparis_id, r.kategori, r.kanal, r.adet, r.birim_fiyat, r.satir_tutari, r.iade,
               r.birim_maliyet_orani,
               f"=D{i}*E{i}",                    # brüt ciro
               f"=I{i}-F{i}",                    # indirim TL
               f"=IF(G{i}=0,F{i},0)",            # net ciro (iade edilen 0)
               f"=IF(G{i}=0,I{i}*H{i},0)",       # maliyet
               f"=K{i}-L{i}"])                   # brüt kâr
son = len(df) + 1

oz = wb.create_sheet("Ozet", 0)
oz.append(["Kategori", "Kanal", "Net ciro (TL)", "Brüt kâr (TL)", "Marj %", "İndirim payı %", "İade oranı %"])
satir = 2
for kategori in sorted(df["kategori"].unique()):
    for kanal in ["Mobil", "Pazaryeri", "Web"]:
        kosul = f'Veri!$B$2:$B${son},$A{satir},Veri!$C$2:$C${son},$B{satir}'
        oz.append([kategori, kanal,
                   f"=SUMIFS(Veri!$K$2:$K${son},{kosul})",
                   f"=SUMIFS(Veri!$M$2:$M${son},{kosul})",
                   f"=ROUND(100*D{satir}/C{satir},1)",
                   f"=ROUND(100*SUMIFS(Veri!$J$2:$J${son},{kosul})/SUMIFS(Veri!$I$2:$I${son},{kosul}),1)",
                   f"=ROUND(100*AVERAGEIFS(Veri!$G$2:$G${son},{kosul}),1)"])
        satir += 1
oz.append(["TOPLAM", "", f"=SUM(C2:C{satir - 1})", f"=SUM(D2:D{satir - 1})", f"=ROUND(100*D{satir}/C{satir},1)"])
oz.conditional_formatting.add(f"E2:E{satir - 1}", ColorScaleRule(start_type="min", start_color="F8696B",
                                                                    end_type="max", end_color="63BE7B"))
for h in oz[1]:
    h.font = Font(bold=True)
for r in oz.iter_rows(min_row=2, max_row=satir, min_col=3, max_col=4):
    for h in r:
        h.number_format = "#,##0"
for sutun, gen in zip("ABCDEFG", (20, 11, 15, 15, 9, 15, 13)):
    oz.column_dimensions[sutun].width = gen
wb.save("ornekler/bva201/excel/karlilik_analizi.xlsx")
print("Oluşturuldu: ornekler/bva201/excel/karlilik_analizi.xlsx ·", len(df), "satır")
