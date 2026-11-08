"""BVA213 · El yazısı rakam tanıma: çok katmanlı yapay sinir ağı (PyTorch).
# test: yavas

Aynı veri, aynı mimari ve aynı eğitim ayarları (Adam, öğrenme oranı 0,001, 30 dönem, 32'lik yığın).
Kurulum: pip install torch    Çalıştırma: python ornekler/bva213/pytorch/rakam_tanima.py
"""

import torch
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

# %% 1) Veri
X, y = load_digits(return_X_y=True)
X_e, X_t, y_e, y_t = train_test_split(X / 16.0, y, test_size=0.2, stratify=y, random_state=42)
X_e, X_t = torch.tensor(X_e, dtype=torch.float32), torch.tensor(X_t, dtype=torch.float32)
y_e, y_t = torch.tensor(y_e), torch.tensor(y_t)

# %% 2) Model: softmax ayrıca eklenmez; CrossEntropyLoss bunu kendi içinde yapar
torch.manual_seed(42)
model = nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
eniyileyici = torch.optim.Adam(model.parameters(), lr=1e-3)
kayip_fonksiyonu = nn.CrossEntropyLoss()
yukleyici = DataLoader(TensorDataset(X_e, y_e), batch_size=32, shuffle=True)

# %% 3) Eğitim döngüsü: ileri geçiş -> kayıp -> geri yayılım (türev) -> ağırlık güncelleme
for donem in range(30):
    model.train()
    for xb, yb in yukleyici:
        eniyileyici.zero_grad()
        kayip = kayip_fonksiyonu(model(xb), yb)
        kayip.backward()
        eniyileyici.step()

# %% 4) Test
model.eval()
with torch.no_grad():
    dogruluk = (model(X_t).argmax(dim=1) == y_t).float().mean().item()
print(f"Parametre sayısı: {sum(p.numel() for p in model.parameters()):,}")
print(f"Test doğruluğu (PyTorch): {dogruluk:.3f}")
