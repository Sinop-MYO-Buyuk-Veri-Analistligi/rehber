"""BVA213 · El yazısı rakam tanıma: aynı sinir ağı JAX ile "elle" (otomatik türev + gradyan inişi).
# test: yavas

JAX, NumPy benzeri yazımla otomatik türev (jax.grad) ve derleme (jax.jit) sunar.
Bu örnekte hazır katman kullanılmadı: ileri geçiş, kayıp ve güncelleme açıkça yazıldı.
Kurulum: pip install jax    Çalıştırma: python ornekler/bva213/jax/rakam_tanima.py
"""

import jax
import jax.numpy as jnp
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

# %% 1) Veri
X, y = load_digits(return_X_y=True)
X_e, X_t, y_e, y_t = train_test_split((X / 16.0).astype("float32"), y, test_size=0.2,
                                      stratify=y, random_state=42)

# %% 2) Parametreler (He başlatma) ve model
def baslat(anahtar):
    k1, k2 = jax.random.split(anahtar)
    return {"W1": jax.random.normal(k1, (64, 64)) * jnp.sqrt(2 / 64), "b1": jnp.zeros(64),
            "W2": jax.random.normal(k2, (64, 10)) * jnp.sqrt(2 / 64), "b2": jnp.zeros(10)}


def ileri(p, x):
    gizli = jax.nn.relu(x @ p["W1"] + p["b1"])
    return gizli @ p["W2"] + p["b2"]          # logit'ler


def kayip(p, x, y):
    log_olasilik = jax.nn.log_softmax(ileri(p, x))
    return -jnp.mean(log_olasilik[jnp.arange(y.shape[0]), y])   # çapraz entropi


@jax.jit
def adim(p, x, y):
    gradyan = jax.grad(kayip)(p, x, y)        # tüm parametrelere göre türev tek satırda
    return jax.tree_util.tree_map(lambda a, g: a - 0.1 * g, p, gradyan)


# %% 3) Mini yığın gradyan inişi (öğrenme oranı 0,1, 30 dönem)
p = baslat(jax.random.PRNGKey(42))
rng = np.random.default_rng(42)
for donem in range(30):
    sira = rng.permutation(len(X_e))
    for i in range(0, len(sira), 32):
        idx = sira[i:i + 32]
        p = adim(p, X_e[idx], y_e[idx])

# %% 4) Test
dogruluk = float(jnp.mean(jnp.argmax(ileri(p, X_t), axis=1) == y_t))
print(f"Parametre sayısı: {sum(v.size for v in p.values()):,}")
print(f"Test doğruluğu (JAX): {dogruluk:.3f}")
