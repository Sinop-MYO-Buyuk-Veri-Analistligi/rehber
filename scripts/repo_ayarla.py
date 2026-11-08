"""Depo GitHub'a yüklendikten sonra yer tutucuları gerçek kullanıcı adıyla değiştirir.

Kullanım:
    python scripts/repo_ayarla.py GITHUB_KULLANICI_ADI [DEPO_ADI]

Örnek:
    python scripts/repo_ayarla.py veyselcicek buyuk-veri-analistligi-rehberi

Değiştirilen yer tutucu: KULLANICI_ADI (ve depo adı farklıysa buyuk-veri-analistligi-rehberi)
"""

from __future__ import annotations

import sys
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
VARSAYILAN_DEPO = "buyuk-veri-analistligi-rehberi"
METIN_UZANTILARI = {".md", ".yml", ".yaml", ".py", ".R", ".cff", ".ipynb", ".txt", ".js", ".sql", ".html"}


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    kullanici = sys.argv[1].strip()
    depo = sys.argv[2].strip() if len(sys.argv) > 2 else VARSAYILAN_DEPO
    sayac = 0
    for yol in KOK.rglob("*"):
        if not yol.is_file() or yol.suffix not in METIN_UZANTILARI:
            continue
        if any(p in {".git", "site", "node_modules"} for p in yol.parts) or yol.name == "repo_ayarla.py":
            continue
        metin = yol.read_text(encoding="utf-8")
        yeni = metin.replace("KULLANICI_ADI", kullanici)
        if depo != VARSAYILAN_DEPO:
            yeni = yeni.replace(VARSAYILAN_DEPO, depo)
        if yeni != metin:
            yol.write_text(yeni, encoding="utf-8")
            sayac += 1
    print(f"{sayac} dosya güncellendi -> github.com/{kullanici}/{depo}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
