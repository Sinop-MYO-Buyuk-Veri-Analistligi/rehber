"""`# %%` hücreli Python örneklerinden Google Colab defterleri (notebooks/*.ipynb) üretir.

Her defter:
  1) Başlık, Colab düğmesi ve betiğin açıklaması (Markdown),
  2) Colab'da depoyu indirip kök klasöre geçen kurulum hücresi,
  3) Betikteki her `# %%` hücresi için bir başlık ve bir kod hücresi içerir.

Kullanım (depo kökünden):
    python scripts/notebook_uret.py
Betikleri değiştirdiğinizde defterleri yeniden üretin; defterleri elle düzenlemeyin.
"""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
HEDEF = KOK / "notebooks"
DEPO = "https://github.com/KULLANICI_ADI/buyuk-veri-analistligi-rehberi"
COLAB = "https://colab.research.google.com/github/KULLANICI_ADI/buyuk-veri-analistligi-rehberi/blob/main/notebooks"


def hucre(tur: str, kaynak: str) -> dict:
    satirlar = kaynak.strip("\n").splitlines(keepends=True)
    h = {"cell_type": tur, "metadata": {}, "source": satirlar}
    if tur == "code":
        h.update({"execution_count": None, "outputs": []})
    return h


def kurulum_kodu(kod: str) -> str:
    satirlar = [
        "# Colab'da çalışıyorsanız bu hücre depoyu indirir ve kök klasöre geçer.",
        "# Kendi bilgisayarınızda depo kök klasöründen açtıysanız hiçbir şey yapmaz.",
        "import os",
        "import subprocess",
        "",
        'if not os.path.exists("ornekler"):',
        f'    subprocess.run(["git", "clone", "-q", "{DEPO}.git"], check=True)',
        '    os.chdir("buyuk-veri-analistligi-rehberi")',
        'print("Çalışma klasörü:", os.getcwd())',
    ]
    ek = []
    if "pyspark" in kod:
        ek += ["# PySpark 4 için Java 17+ ve pyspark paketi gerekir",
               "!apt-get -qq install -y openjdk-17-jdk-headless > /dev/null",
               "%pip install -q pyspark"]
    if "pytesseract" in kod:
        ek += ["# Tesseract programı ve Türkçe dil paketi",
               "!apt-get -qq install -y tesseract-ocr tesseract-ocr-tur > /dev/null",
               "%pip install -q pytesseract"]
    if "transformers" in kod:
        ek += ["%pip install -q transformers datasets accelerate"]
    if ek:
        satirlar += [""] + ek
    return "\n".join(satirlar)


def donustur(betik: Path) -> tuple[str, str]:
    metin = betik.read_text(encoding="utf-8")
    modul = ast.parse(metin)
    aciklama = ast.get_docstring(modul) or ""
    # Belge dizesini koddan çıkar
    govde = metin
    if aciklama and modul.body and isinstance(modul.body[0], ast.Expr):
        govde = "\n".join(metin.splitlines()[modul.body[0].end_lineno:])

    goreli = betik.relative_to(KOK).as_posix()
    parcalar = goreli.split("/")
    ders = parcalar[1]
    ad = f"{ders}_{betik.stem}"
    alt = parcalar[2] if len(parcalar) > 3 else ""
    if alt and alt not in ("python",):
        ad = f"{ders}_{alt}_{betik.stem}"

    ilk_satir, _, kalan = aciklama.partition("\n")
    hucreler = [
        hucre("markdown",
              f"# {ilk_satir.strip()}\n\n"
              f"[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB}/{ad}.ipynb)\n\n"
              + (kalan.strip() + "\n\n" if kalan.strip() else "")
              + f"Kaynak betik: [`{goreli}`]({DEPO}/blob/main/{goreli}) · "
              "Rehber: Büyük Veri Analistliği Rehberi (Öğr. Gör. Veysel ÇİÇEK · Özverili Yapay Zeka Kulübü)"),
        hucre("code", kurulum_kodu(metin)),
    ]

    bloklar = re.split(r"^# %%(.*)$", govde, flags=re.M)
    on_kod = bloklar[0].strip()
    if on_kod:
        hucreler.append(hucre("code", on_kod))
    for i in range(1, len(bloklar), 2):
        baslik = bloklar[i].strip()
        kod = bloklar[i + 1].strip()
        if baslik:
            hucreler.append(hucre("markdown", f"### {baslik}"))
        if kod:
            hucreler.append(hucre("code", kod))

    for i, h in enumerate(hucreler):
        h["id"] = f"hucre-{i:02d}"

    defter = {
        "cells": hucreler,
        "metadata": {
            "colab": {"provenance": []},
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    (HEDEF / f"{ad}.ipynb").write_text(json.dumps(defter, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return ad, ilk_satir.strip()


def main() -> None:
    HEDEF.mkdir(exist_ok=True)
    for eski in HEDEF.glob("*.ipynb"):
        eski.unlink()
    betikler = sorted(p for p in (KOK / "ornekler").rglob("*.py")
                      if re.search(r"^# %%", p.read_text(encoding="utf-8"), re.M))
    satirlar = [
        "# Colab Defterleri",
        "",
        "Bu klasördeki defterler `ornekler/` içindeki Python betiklerinden `scripts/notebook_uret.py` ile otomatik üretilir.",
        "Bir defteri açmak için **Colab'da aç** düğmesine tıklayın. İlk hücre depoyu ve veri setini indirir.",
        "",
        "| Defter | Konu | Aç |",
        "|---|---|---|",
    ]
    for betik in betikler:
        ad, baslik = donustur(betik)
        rozet = f"[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB}/{ad}.ipynb)"
        satirlar.append(f"| `{ad}.ipynb` | {baslik} | {rozet} |")
    satirlar += ["", "Not: Derin öğrenme (BVA213) ve BERT ince ayarı (BVA110) defterlerinde Colab'ın GPU çalışma "
                 "zamanını seçmeniz önerilir: *Çalışma zamanı > Çalışma zamanı türünü değiştir > GPU*.", ""]
    (HEDEF / "README.md").write_text("\n".join(satirlar), encoding="utf-8")
    print(f"{len(betikler)} defter üretildi -> notebooks/")


if __name__ == "__main__":
    main()
