"""YD101 · Veri sözlüğünden Anki ve Quizlet'e aktarılabilir kelime kartları üretir.

Aralıklı tekrar (spaced repetition) uygulamaları kelime öğrenmenin en etkili yollarından biridir.
Çalıştırma (depo kök klasöründen):  python ornekler/yd101/anki_kartlari_uret.py
Çıktılar:
  ornekler/yd101/cikti/anki_kartlari.txt    -> Anki: Dosya > İçe Aktar (alan ayırıcı: Sekme)
  ornekler/yd101/cikti/quizlet_kartlari.txt -> Quizlet: Oluştur > İçe aktar (Sekme / Yeni satır)
"""

import csv
from pathlib import Path

kaynak = Path("ornekler/yd101/veri_sozlugu_tr_en.csv")
hedef = Path("ornekler/yd101/cikti")
hedef.mkdir(exist_ok=True)

with kaynak.open(encoding="utf-8") as f:
    terimler = list(csv.DictReader(f))

with (hedef / "anki_kartlari.txt").open("w", encoding="utf-8") as anki, \
     (hedef / "quizlet_kartlari.txt").open("w", encoding="utf-8") as quizlet:
    anki.write("#separator:tab\n#html:true\n")
    for t in terimler:
        on_yuz = f"<b>{t['ingilizce']}</b><br><i>{t['ornek_cumle']}</i>"
        anki.write(f"{on_yuz}\t{t['turkce']}\n")
        quizlet.write(f"{t['ingilizce']}\t{t['turkce']} — {t['ornek_cumle']}\n")

print(f"{len(terimler)} terim için kart üretildi -> {hedef}/")
