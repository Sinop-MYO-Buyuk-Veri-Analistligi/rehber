"""BVA109 · Doğrusal talep modeli ve kârı en büyükleyen fiyat (Python: NumPy + SymPy).

Matematik konuları: doğrusal fonksiyon, matris çarpımı ve tersi (en küçük kareler),
türev ve ekstremum (en büyük değer) koşulu.

Çalıştırma (depo kök klasöründen):
    python ornekler/bva109/python/fiyat_optimizasyonu.py
"""

import numpy as np
import sympy as sp

# %% 1) Varsayımsal fiyat deneyi: "Fındık Ezmesi 350 g" için 8 farklı fiyat ve haftalık satış
fiyat = np.array([150, 160, 170, 180, 190, 200, 210, 220], dtype=float)
satis = np.array([520, 495, 470, 440, 420, 390, 365, 340], dtype=float)
birim_maliyet = 80.0

# %% 2) En küçük kareler: q = a + b*p  ->  beta = (X^T X)^(-1) X^T y
X = np.column_stack([np.ones_like(fiyat), fiyat])     # 8x2 tasarım matrisi
beta = np.linalg.inv(X.T @ X) @ X.T @ satis            # normal denklemler
a, b = beta
print(f"Talep fonksiyonu: q(p) = {a:.2f} + ({b:.4f}) * p")
print("Kontrol (lstsq):", np.round(np.linalg.lstsq(X, satis, rcond=None)[0], 4))

# %% 3) Kâr fonksiyonu ve türev: K(p) = (p - c) * q(p);  K'(p) = 0 noktası
p = sp.symbols("p")
kar = (p - birim_maliyet) * (a + b * p)
turev = sp.diff(kar, p)
p_opt = float(sp.solve(sp.Eq(turev, 0), p)[0])
ikinci_turev = float(sp.diff(kar, p, 2))
print(f"K'(p) = {sp.simplify(turev)}")
print(f"En iyi fiyat p* = {p_opt:.2f} TL  (K''(p) = {ikinci_turev:.4f} < 0 olduğu için en büyük nokta)")
print(f"Beklenen satış q(p*) = {a + b * p_opt:.1f} adet/hafta, kâr = {float(kar.subs(p, p_opt)):,.0f} TL/hafta")
