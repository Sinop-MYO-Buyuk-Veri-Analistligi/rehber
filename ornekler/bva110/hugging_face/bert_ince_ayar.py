"""BVA110 · Türkçe BERT (BERTurk) modelini duygu analizi için ince ayarlama (Hugging Face Transformers).
# test: atla  (İnternetten ~440 MB model indirir; GPU önerilir. Google Colab'da ücretsiz GPU ile çalıştırın.)

Kurulum:  pip install "transformers>=4.40" torch accelerate
Çalıştırma (depo kök klasöründen):  python ornekler/bva110/hugging_face/bert_ince_ayar.py
Önce scikit-learn örneğini çalıştırın; aynı test kümesi (test_yorumlari.csv) kullanılır.
"""

import numpy as np
import pandas as pd
import torch
from sklearn.metrics import classification_report
from transformers import (AutoModelForSequenceClassification, AutoTokenizer, Trainer,
                          TrainingArguments)

MODEL_ADI = "dbmdz/bert-base-turkish-cased"   # BERTurk: Türkçe metinlerle önceden eğitilmiş BERT
ETIKETLER = ["olumlu", "nötr", "olumsuz"]
etiket_no = {e: i for i, e in enumerate(ETIKETLER)}

# %% 1) Veri: test kümesi scikit-learn örneğiyle aynı, geri kalanı eğitim
tum = pd.read_csv("ornekler/veri/yorumlar.csv")
test = pd.read_csv("ornekler/bva110/test_yorumlari.csv")
egitim = tum[~tum["yorum_id"].isin(test["yorum_id"])]

tokenizer = AutoTokenizer.from_pretrained(MODEL_ADI)


class YorumVerisi(torch.utils.data.Dataset):
    """Metinleri modelin anlayacağı sayı dizilerine (token kimliklerine) çevirir."""

    def __init__(self, metinler, etiketler):
        self.kodlama = tokenizer(list(metinler), truncation=True, padding=True, max_length=96)
        self.etiketler = [etiket_no[e] for e in etiketler]

    def __len__(self):
        return len(self.etiketler)

    def __getitem__(self, i):
        oge = {k: torch.tensor(v[i]) for k, v in self.kodlama.items()}
        oge["labels"] = torch.tensor(self.etiketler[i])
        return oge


# %% 2) Önceden eğitilmiş modelin üstüne 3 sınıflı bir sınıflandırma katmanı ekle
model = AutoModelForSequenceClassification.from_pretrained(MODEL_ADI, num_labels=len(ETIKETLER))
ayarlar = TrainingArguments(output_dir="ornekler/bva110/cikti/berturk", num_train_epochs=2,
                            per_device_train_batch_size=16, learning_rate=2e-5,
                            weight_decay=0.01, logging_steps=50, report_to="none", seed=42)
egitici = Trainer(model=model, args=ayarlar,
                  train_dataset=YorumVerisi(egitim["yorum"], egitim["duygu"]))
egitici.train()

# %% 3) Aynı test kümesinde değerlendir
cikti = egitici.predict(YorumVerisi(test["yorum"], test["duygu"]))
tahmin = [ETIKETLER[i] for i in np.argmax(cikti.predictions, axis=1)]
print(classification_report(test["duygu"], tahmin, digits=3))
