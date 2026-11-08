"""BVA219 · Aynı fatura: EasyOCR (derin öğrenme tabanlı, açık kaynak OCR).
# test: atla  (İlk çalıştırmada internetten ~100 MB model indirir.)

Kurulum: pip install easyocr      Çalıştırma: python ornekler/bva219/easyocr/fatura_oku.py
EasyOCR metni algılamak için CRAFT, tanımak için CRNN tabanlı sinir ağları kullanır; GPU varsa hızlanır.
"""

import easyocr

okuyucu = easyocr.Reader(["tr", "en"], gpu=False)          # Türkçe + İngilizce modeller
sonuclar = okuyucu.readtext("ornekler/bva219/ornek_fatura.png", detail=1, paragraph=False)
for kutu, metin, guven in sonuclar:
    print(f"{guven:5.2f}  {metin}")                        # her satır için güven puanı
