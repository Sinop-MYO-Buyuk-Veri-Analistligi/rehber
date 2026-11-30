"""Ders sayfalarındaki "Temel kavramlar sözlüğü" tablolarını birleştirip docs/kaynaklar/sozluk.md üretir.

Kullanım (depo kökünden):
    python scripts/sozluk_uret.py

Ders sayfasındaki bir terimi değiştirdiğinizde bu betiği yeniden çalıştırın.
"""

from __future__ import annotations

import re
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
    sozluk = bolum(metin, r"^## (?:\d+\. )?.*[Ss]özlü")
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

harfler: dict[str, list[dict]] = {}
for kayit in sirali:
    harfler.setdefault(bas_harf(kayit["tr"]), []).append(kayit)


def harf_kimligi(harf: str) -> str:
    return "harf-" + ("0-9" if harf == "0–9" else tr_kucuk(harf))


def duz(metin: str) -> str:
    """Açılır kutu başlığı için biçim işaretlerini temizler."""
    return re.sub(r"[*`_\[\]\"]", "", metin).strip()


cikti = [
    "---",
    "title: Sözlük (TR–EN)",
    "description: Rehberdeki tüm derslerin temel kavramları; Türkçe terim, İngilizce karşılığı, kısa açıklama ve ilgili ders.",
    "---",
    "",
    "# Sözlük (TR–EN)",
    "",
    '<div class="kisaca" markdown>',
    f'<div class="etiketler"><span class="ana">{len(sirali)} terim</span><span>Türkçe ↔ İngilizce</span>'
    f"<span>{len(excel_islevleri)} Excel işlevi</span></div>",
    "",
    "- Ders sayfalarındaki terim tablolarından **otomatik olarak** derlenir; her terimin İngilizcesi, kısa açıklaması ve geçtiği ders bir arada.",
    "- Harfe tıklayın, liste açılsın. Bir terimi aramak için üstteki arama kutusunu kullanın.",
    "- Genel iş ve veri İngilizcesi için [YD101'in 80 terimlik sözlüğüne](../dersler/3-yariyil/yd101-yabanci-dil-1.md) bakın.",
    "</div>",
    "",
    '<nav class="harfler" aria-label="Harfler">'
    + "".join(f'<a href="#{harf_kimligi(h)}">{h}</a>' for h in harfler)
    + "</nav>",
    "",
]

for harf, liste in harfler.items():
    ornek = ", ".join(duz(k["tr"]) for k in liste[:3])
    baslik = f"{len(liste)} terim · {ornek}" + ("…" if len(liste) > 3 else "")
    cikti += ["", f"## {harf} {{#{harf_kimligi(harf)} .harf}}", "", f'??? abstract "{baslik}"', "",
              "    | Türkçe | İngilizce | Kısa açıklama | Ders |", "    |---|---|---|---|"]
    for kayit in liste:
        dersler = ", ".join(f"[{d}]({yol})" for d, yol in kayit["dersler"])
        cikti.append(f"    | {kayit['tr']} | {kayit['en']} | {kayit['aciklama']} | {dersler} |")

if excel_islevleri:
    cikti += [
        "",
        "## Excel işlev adları (Türkçe ↔ İngilizce)",
        "",
        "Türkçe Excel'de işlev adları da Türkçedir. Dosya başka dildeki Excel'de açıldığında adlar otomatik çevrilir. "
        "Ayrıntılar: [BVA113](../dersler/1-yariyil/bva113-ileri-ofis-uygulamalari.md).",
        "",
        f'??? abstract "{len(excel_islevleri)} işlevi göster"',
        "",
        "    | Türkçe | İngilizce | Ne yapar? |",
        "    |---|---|---|",
    ]
    for tr, en, aciklama in excel_islevleri:
        cikti.append(f"    | {tr} | {en} | {aciklama} |")

cikti.append("")
cikti.append("<small>Bu sayfa `scripts/sozluk_uret.py` ile üretilir; doğrudan düzenlemeyin.</small>")
cikti.append("")
HEDEF.write_text("\n".join(cikti), encoding="utf-8")
print(f"{len(sirali)} terim ve {len(excel_islevleri)} Excel işlevi -> {HEDEF.relative_to(DOCS.parent)}")
