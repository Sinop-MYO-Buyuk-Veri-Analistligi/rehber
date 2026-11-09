"""Ders sayfalarındaki "Temel kavramlar sözlüğü" tablolarını birleştirip docs/kaynaklar/sozluk.md üretir.

Kullanım (depo kökünden):
    python scripts/sozluk_uret.py

Ders sayfasındaki bir terimi değiştirdiğinizde bu betiği yeniden çalıştırın.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ortak import (DOCS, bas_harf, baglantilari_tasi, bolum, sayfa_etiketi,  # noqa: E402
                   sayfa_listesi, tr_kucuk, tr_sirala_anahtari)

HEDEF = DOCS / "kaynaklar" / "sozluk.md"


def tablo_satirlari(metin: str) -> list[list[str]]:
    satirlar = []
    for satir in metin.splitlines():
        satir = satir.strip()
        if not satir.startswith("|"):
            continue
        hucreler = [h.strip() for h in satir.strip("|").split("|")]
        if all(set(h) <= set("-: ") for h in hucreler):
            continue  # ayırıcı satır
        satirlar.append(hucreler)
    return satirlar[1:] if satirlar else []  # başlık satırını at


terimler: dict[str, dict] = {}
excel_islevleri: list[tuple[str, str, str]] = []

for sayfa in sayfa_listesi():
    metin = sayfa.read_text(encoding="utf-8")
    sozluk = bolum(metin, r"^## 3\.")
    etiket = sayfa_etiketi(sayfa)
    goreli = Path("..") / sayfa.relative_to(DOCS)
    for hucre in tablo_satirlari(sozluk):
        if len(hucre) < 3:
            continue
        if etiket == "YD101":
            continue  # Genel İngilizce sözlük ayrı CSV dosyasında tutuluyor
        tr, en, aciklama = hucre[0], hucre[1], baglantilari_tasi(hucre[2], sayfa, HEDEF)
        if etiket == "BVA113":
            excel_islevleri.append((tr, en, aciklama))
            continue
        anahtar = tr_kucuk(tr.replace("*", "").strip())
        kayit = terimler.setdefault(anahtar, {"tr": tr, "en": en, "aciklama": aciklama, "dersler": []})
        if etiket not in [d for d, _ in kayit["dersler"]]:
            kayit["dersler"].append((etiket, goreli.as_posix()))

sirali = sorted(terimler.values(), key=lambda k: tr_sirala_anahtari(k["tr"]))

cikti = [
    "---",
    "title: Sözlük (TR–EN)",
    "description: Rehberdeki tüm derslerin temel kavramları; Türkçe terim, İngilizce karşılığı, kısa açıklama ve ilgili ders.",
    "---",
    "",
    "# Sözlük (TR–EN)",
    "",
    f"Bu sözlük, ders sayfalarındaki terim tablolarından **otomatik olarak** derlenir ({len(sirali)} terim). "
    "Bir terimin ayrıntısı için ilgili ders bağlantısına tıklayın. "
    "Genel iş ve veri İngilizcesi için [YD101'in 80 terimlik sözlüğüne](../dersler/3-yariyil/yd101-yabanci-dil-1.md) bakın.",
    "",
    '!!! tip "Arama"',
    "    Sayfada bir terimi hızla bulmak için tarayıcınızın arama kısayolunu (++ctrl+f++ veya ++cmd+f++) "
    "ya da sitenin üst kısmındaki arama kutusunu kullanın.",
    "",
]

mevcut_harf = None
for kayit in sirali:
    harf = bas_harf(kayit["tr"])
    if harf != mevcut_harf:
        mevcut_harf = harf
        cikti += ["", f"## {harf}", "", "| Türkçe | İngilizce | Kısa açıklama | Ders |", "|---|---|---|---|"]
    dersler = ", ".join(f"[{d}]({yol})" for d, yol in kayit["dersler"])
    cikti.append(f"| {kayit['tr']} | {kayit['en']} | {kayit['aciklama']} | {dersler} |")

if excel_islevleri:
    cikti += [
        "",
        "## Excel işlev adları (Türkçe ↔ İngilizce)",
        "",
        "Türkçe Excel'de işlev adları da Türkçedir. Dosya başka dildeki Excel'de açıldığında adlar otomatik çevrilir. "
        "Ayrıntılar: [BVA113](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md).",
        "",
        "| Türkçe | İngilizce | Ne yapar? |",
        "|---|---|---|",
    ]
    for tr, en, aciklama in excel_islevleri:
        cikti.append(f"| {tr} | {en} | {aciklama} |")

cikti.append("")
cikti.append("<small>Bu sayfa `scripts/sozluk_uret.py` ile üretilir; doğrudan düzenlemeyin.</small>")
cikti.append("")
HEDEF.write_text("\n".join(cikti), encoding="utf-8")
print(f"{len(sirali)} terim ve {len(excel_islevleri)} Excel işlevi -> {HEDEF.relative_to(DOCS.parent)}")
