"""BVA118 · Erişim destekli üretimin (RAG) "erişim" adımı — internet ve API gerektirmez.

RAG = Önce şirketin kendi belgelerinden soruyla en ilgili parçaları BUL (erişim),
sonra bu parçaları istemin içine koyarak dil modelinden yanıt ÜRET.
Bu betik birinci adımı TF-IDF benzerliği ile yapar ve modele gidecek istemi yazdırır.
Gerçek sistemlerde TF-IDF yerine anlamsal gömmeler ve bir vektör veritabanı kullanılır.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva118/rag_erisim_ornegi.py
"""

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SORU = "Aldığım montu kaç gün içinde iade edebilirim, kargo ücretini kim öder?"

# %% 1) Belgeleri cümle gruplarına (parçalara) ayır
parcalar, kaynaklar = [], []
for dosya in sorted(Path("ornekler/bva118/bilgi_bankasi").glob("*.md")):
    for satir in dosya.read_text(encoding="utf-8").splitlines():
        if satir.strip() and not satir.startswith("#"):
            parcalar.append(satir.strip())
            kaynaklar.append(dosya.name)

# %% 2) Soru ile her parça arasındaki benzerliği hesapla (karakter n-gramları Türkçe eklere dayanıklıdır)
vektorlestirici = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))
matris = vektorlestirici.fit_transform(parcalar + [SORU])
benzerlik = cosine_similarity(matris[-1], matris[:-1]).ravel()
en_iyi = benzerlik.argsort()[::-1][:3]

print("Soruyla en ilgili 3 parça:")
for i in en_iyi:
    print(f"  [{benzerlik[i]:.2f}] ({kaynaklar[i]}) {parcalar[i]}")

# %% 3) Dil modeline gönderilecek istem: yalnızca bulunan belgelere dayanmasını iste
baglam = "\n".join(f"- {parcalar[i]} (kaynak: {kaynaklar[i]})" for i in en_iyi)
istem = (f"Aşağıdaki şirket belgelerine dayanarak müşterinin sorusunu yanıtla. "
         f"Belgelerde yanıt yoksa 'Bu konuda bilgim yok' de ve uydurma.\n\n"
         f"BELGELER:\n{baglam}\n\nSORU: {SORU}\nYANIT:")
print("\nModele gidecek istem:\n" + istem)
