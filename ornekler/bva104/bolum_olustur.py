"""BVA104 · Eğitim/test bölümlemesini bir kez üretip dosyaya yazar.

Python, R ve KNIME örneklerinin AYNI müşterilerle eğitilip test edilmesi için
bölümleme dosyada saklanır: ornekler/bva104/egitim_test_bolumu.csv
Katmanlı (stratified) %70 eğitim / %30 test, random_state = 42.
"""

import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("ornekler/veri/musteri_kayip.csv")
egitim, test = train_test_split(df["musteri_id"], test_size=0.30, stratify=df["kayip"], random_state=42)
bolum = pd.concat([pd.DataFrame({"musteri_id": egitim, "bolum": "egitim"}),
                   pd.DataFrame({"musteri_id": test, "bolum": "test"})]).sort_values("musteri_id")
bolum.to_csv("ornekler/bva104/egitim_test_bolumu.csv", index=False)
print(bolum["bolum"].value_counts())
