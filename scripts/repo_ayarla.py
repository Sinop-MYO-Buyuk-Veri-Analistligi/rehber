"""Bağlantılardaki GitHub kullanıcı adını (ve isterseniz depo adını) değiştirir.

Depoyu kendi hesabınıza çatalladıysanız (fork), site, Colab ve rozet bağlantılarını
kendi adınıza çevirmek için kullanın. Mevcut kullanıcı adı mkdocs.yml içindeki
repo_url satırından okunur.

Kullanım (depo kökünden):
    python scripts/repo_ayarla.py YENI_KULLANICI_ADI [YENI_DEPO_ADI]

Örnek:
    python scripts/repo_ayarla.py ayseyilmaz
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
VARSAYILAN_DEPO = "buyuk-veri-analistligi-rehberi"
METIN_UZANTILARI = {".md", ".yml", ".yaml", ".py", ".R", ".cff", ".ipynb", ".txt", ".js", ".sql", ".html"}


def mevcut_depo() -> tuple[str, str]:
    """mkdocs.yml'deki repo_url'den (kullanıcı, depo) çiftini okur."""
    ayar = (KOK / "mkdocs.yml").read_text(encoding="utf-8")
    eslesme = re.search(r"^repo_url:\s*https://github\.com/([^/\s]+)/([^/\s]+)", ayar, re.M)
    if not eslesme:
        return "KULLANICI_ADI", VARSAYILAN_DEPO
    return eslesme.group(1), eslesme.group(2).rstrip("/")


def tam_kelime(metin: str, eski: str, yeni: str) -> str:
    """Yalnızca tam sözcük olarak geçen eski değeri değiştirir (ör. KULLANICI_ADINIZ'a dokunmaz)."""
    return re.sub(rf"(?<![\w-]){re.escape(eski)}(?![\w-])", yeni, metin)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    yeni_kullanici = sys.argv[1].strip()
    eski_kullanici, eski_depo = mevcut_depo()
    yeni_depo = sys.argv[2].strip() if len(sys.argv) > 2 else eski_depo

    sayac = 0
    for yol in KOK.rglob("*"):
        if not yol.is_file() or yol.suffix not in METIN_UZANTILARI:
            continue
        if any(p in {".git", "site", "node_modules", ".venv"} for p in yol.parts) or yol.name == "repo_ayarla.py":
            continue
        metin = yol.read_text(encoding="utf-8")
        yeni = tam_kelime(metin, eski_kullanici, yeni_kullanici)
        if yeni_depo != eski_depo:
            yeni = tam_kelime(yeni, eski_depo, yeni_depo)
        # GitHub Pages alan adları küçük harfle yazılır: Kullanici-Adi.github.io -> kullanici-adi.github.io
        yeni = re.sub(r"(?<=https://)([A-Za-z0-9-]+)(?=\.github\.io)", lambda m: m.group(1).lower(), yeni)
        if yeni != metin:
            yol.write_text(yeni, encoding="utf-8")
            sayac += 1
    print(f"{sayac} dosya güncellendi: github.com/{eski_kullanici}/{eski_depo} -> github.com/{yeni_kullanici}/{yeni_depo}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
