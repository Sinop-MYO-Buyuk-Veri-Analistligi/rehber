"""BVA213 · El yazısı rakam tanıma: çok katmanlı yapay sinir ağı (Keras 3 / TensorFlow).
# test: yavas

Veri: scikit-learn ile gelen 8x8 piksel 1.797 rakam görüntüsü (internet gerektirmez).
Model: 64 girdi -> 64 nöronlu gizli katman (ReLU) -> 10 çıktı (softmax). Adam, 30 dönem.
Kurulum: pip install keras tensorflow    Çalıştırma: python ornekler/bva213/keras/rakam_tanima.py
"""

import os

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")   # TensorFlow bilgi mesajlarını gizle

import keras
from keras import layers
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

# %% 1) Veri: piksel değerlerini 0-1 aralığına ölçekle, %80 eğitim / %20 test
X, y = load_digits(return_X_y=True)
X = (X / 16.0).astype("float32")
X_e, X_t, y_e, y_t = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

# %% 2) Modeli tanımla
keras.utils.set_random_seed(42)
model = keras.Sequential([
    keras.Input(shape=(64,)),
    layers.Dense(64, activation="relu"),
    layers.Dense(10, activation="softmax"),
])
model.compile(optimizer=keras.optimizers.Adam(learning_rate=1e-3),
              loss="sparse_categorical_crossentropy", metrics=["accuracy"])

# %% 3) Eğit ve test et
gecmis = model.fit(X_e, y_e, epochs=30, batch_size=32, validation_split=0.1, verbose=0)
_, dogruluk = model.evaluate(X_t, y_t, verbose=0)
print(f"Parametre sayısı: {model.count_params():,}")
print(f"Son dönem eğitim doğruluğu: {gecmis.history['accuracy'][-1]:.3f} · "
      f"doğrulama: {gecmis.history['val_accuracy'][-1]:.3f}")
print(f"Test doğruluğu (Keras/TensorFlow): {dogruluk:.3f}")
