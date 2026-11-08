"""BVA229 · İş listesinden kritik yol (CPM) hesabı ve Gantt şeması (Python).

Kritik yol yöntemi: Her görevin en erken başlama/bitiş (ileri geçiş) ve en geç başlama/bitiş
(geri geçiş) zamanları hesaplanır. Bolluğu (float) sıfır olan görevler kritik yoldur;
bunlardan biri gecikirse proje gecikir.

Çalıştırma (depo kök klasöründen):  python ornekler/bva229/kritik_yol_ve_gantt.py
Çıktı: docs/assets/gorseller/bva229_gantt.png
"""

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("ornekler/bva229/proje_is_listesi.csv").fillna({"onceki_gorevler": ""})
df["onceki"] = df["onceki_gorevler"].apply(lambda s: [g for g in s.split(";") if g])
sure = dict(zip(df["gorev_id"], df["sure_gun"]))
onceki = dict(zip(df["gorev_id"], df["onceki"]))

# %% 1) İleri geçiş: en erken başlama (EB) ve en erken bitiş (EF) — görevler bağımlılık sırasında
eb, ef = {}, {}
for g in df["gorev_id"]:
    eb[g] = max((ef[o] for o in onceki[g]), default=0)
    ef[g] = eb[g] + sure[g]
proje_suresi = max(ef.values())

# %% 2) Geri geçiş: en geç bitiş (LF) ve en geç başlama (LB)
sonraki = {g: [h for h in df["gorev_id"] if g in onceki[h]] for g in df["gorev_id"]}
lf, lb = {}, {}
for g in reversed(df["gorev_id"].tolist()):
    lf[g] = min((lb[s] for s in sonraki[g]), default=proje_suresi)
    lb[g] = lf[g] - sure[g]

df["en_erken_baslama"] = df["gorev_id"].map(eb)
df["bolluk_gun"] = df["gorev_id"].map(lambda g: lb[g] - eb[g])
df["kritik"] = df["bolluk_gun"] == 0
print(f"Proje süresi: {proje_suresi} iş günü")
print("Kritik yol:", " → ".join(df.loc[df["kritik"], "gorev_id"]))
print(df[["gorev_id", "ozet", "sure_gun", "en_erken_baslama", "bolluk_gun"]].to_string(index=False))

# %% 3) Gantt şeması: kritik görevler kırmızı
fig, ax = plt.subplots(figsize=(11, 5.5), dpi=100)
for i, r in df.iloc[::-1].reset_index(drop=True).iterrows():
    ax.barh(i, r["sure_gun"], left=r["en_erken_baslama"], color="#E53935" if r["kritik"] else "#5C6BC0")
    ax.text(r["en_erken_baslama"] + 0.15, i, r["gorev_id"], va="center", color="white", fontsize=8, fontweight="bold")
ax.set_yticks(range(len(df)))
ax.set_yticklabels(df["ozet"].iloc[::-1], fontsize=8)
ax.set_xlabel("İş günü")
ax.set_title(f"Kayıp analitiği projesi · Gantt şeması (kırmızı = kritik yol, toplam {proje_suresi} gün)", loc="left")
ax.grid(axis="x", alpha=0.3)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("docs/assets/gorseller/bva229_gantt.png")
