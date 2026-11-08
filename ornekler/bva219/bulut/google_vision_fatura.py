"""BVA219 · Aynı fatura: Google Cloud Vision API (bulut belge OCR).
# test: atla  (Google Cloud hesabı, faturalandırma ve kimlik bilgisi gerektirir.)

Kurulum: pip install google-cloud-vision
Kimlik:  gcloud auth application-default login   (veya GOOGLE_APPLICATION_CREDENTIALS)
Çalıştırma (depo kök klasöründen):  python ornekler/bva219/bulut/google_vision_fatura.py
KVKK notu: Kişisel veri içeren gerçek belgeleri buluta göndermeden önce yurt dışına aktarım
kurallarını ve şirket politikasını kontrol edin (bkz. rehberdeki KVKK sayfası).
"""

from google.cloud import vision

istemci = vision.ImageAnnotatorClient()
with open("ornekler/bva219/ornek_fatura.png", "rb") as f:
    gorsel = vision.Image(content=f.read())

# document_text_detection: yoğun metinli belgeler için optimize edilmiş OCR
yanit = istemci.document_text_detection(image=gorsel, image_context={"language_hints": ["tr"]})
if yanit.error.message:
    raise RuntimeError(yanit.error.message)
print(yanit.full_text_annotation.text)
