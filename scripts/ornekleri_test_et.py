"""Depodaki tüm kod örneklerini çalıştırıp sonuçlarını raporlar.

Kullanım (depo kök klasöründen):
    python scripts/ornekleri_test_et.py            # bulunabilen her şeyi çalıştırır
    python scripts/ornekleri_test_et.py --hizli    # "test: yavas" işaretli dosyaları atlar
    python scripts/ornekleri_test_et.py bva107     # yalnızca adında bva107 geçenler

Bir dosyanın ilk 5 satırında şu işaretler varsa:
    test: atla   -> hiç çalıştırılmaz (ör. bulut hesabı veya ücretli yazılım gerektirir)
    test: yavas  -> --hizli modunda atlanır
    motor: duckdb | postgresql | mysql | sqlite   -> .sql dosyasının çalışacağı veritabanı
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
ORNEKLER = KOK / "ornekler"
UZANTILAR = {".py", ".R", ".js", ".m", ".java", ".cpp", ".sql", ".sps"}


def isaretler(dosya: Path) -> str:
    try:
        with dosya.open(encoding="utf-8") as f:
            return " ".join(f.readline() for _ in range(5)).lower()
    except UnicodeDecodeError:
        return ""


def komut_olustur(dosya: Path, bas: str) -> list[str] | None:
    uz = dosya.suffix
    if uz == ".py":
        return [sys.executable, str(dosya)]
    if uz == ".R":
        return ["Rscript", "--vanilla", str(dosya)] if shutil.which("Rscript") else None
    if uz == ".js":
        return ["node", str(dosya)] if shutil.which("node") else None
    if uz == ".m":
        return ["octave", "--no-gui", "--quiet", str(dosya)] if shutil.which("octave") else None
    if uz == ".java":
        return ["java", str(dosya)] if shutil.which("java") else None
    if uz == ".cpp":
        if not shutil.which("g++"):
            return None
        cikti = Path(tempfile.gettempdir()) / f"bva_{dosya.stem}"
        return ["bash", "-c", f"g++ -O2 -std=c++17 '{dosya}' -o '{cikti}' && '{cikti}'"]
    if uz == ".sps":
        return ["pspp", "-O", "format=txt", "-o", os.devnull, str(dosya)] if shutil.which("pspp") else None
    if uz == ".sql":
        if "motor: duckdb" in bas:
            kod = ("import duckdb,sys; con=duckdb.connect(); "
                   "con.execute(open(sys.argv[1],encoding='utf-8').read()); print('tamam')")
            return [sys.executable, "-c", kod, str(dosya)]
        if "motor: sqlite" in bas:
            kod = ("import sqlite3,sys; con=sqlite3.connect(':memory:'); "
                   "con.executescript(open(sys.argv[1],encoding='utf-8').read()); print('tamam')")
            return [sys.executable, "-c", kod, str(dosya)]
        if "motor: postgresql" in bas and os.environ.get("BVA_PG_DSN"):
            return ["psql", os.environ["BVA_PG_DSN"], "-v", "ON_ERROR_STOP=1", "-q", "-f", str(dosya)]
        if "motor: mysql" in bas and os.environ.get("BVA_MYSQL_KOMUT"):
            return ["bash", "-c", f"{os.environ['BVA_MYSQL_KOMUT']} < '{dosya}'"]
        return None
    return None


def main() -> int:
    hizli = "--hizli" in sys.argv
    filtre = [a for a in sys.argv[1:] if not a.startswith("--")]
    dosyalar = sorted(p for p in ORNEKLER.rglob("*") if p.suffix in UZANTILAR and "veri" not in p.parts[-2:-1])
    if filtre:
        dosyalar = [p for p in dosyalar if any(f in str(p) for f in filtre)]

    ortam = dict(os.environ, MPLBACKEND="Agg", PYTHONIOENCODING="utf-8", PYTHONHASHSEED="0",
                 LANG="C.UTF-8", LC_ALL="C.UTF-8")
    sonuc = []
    for dosya in dosyalar:
        bas = isaretler(dosya)
        goreli = dosya.relative_to(KOK)
        if "test: atla" in bas:
            sonuc.append((goreli, "ATLANDI", "işaretli", 0.0))
            continue
        if hizli and "test: yavas" in bas:
            sonuc.append((goreli, "ATLANDI", "yavaş", 0.0))
            continue
        komut = komut_olustur(dosya, bas)
        if komut is None:
            sonuc.append((goreli, "ATLANDI", "araç yok", 0.0))
            continue
        t0 = time.time()
        try:
            r = subprocess.run(komut, cwd=KOK, env=ortam, capture_output=True, text=True, timeout=900)
            durum = "GEÇTİ" if r.returncode == 0 else "HATA"
            detay = "" if r.returncode == 0 else (r.stderr or r.stdout).strip().splitlines()[-1:][0][:120] if (r.stderr or r.stdout).strip() else "çıkış kodu " + str(r.returncode)
        except subprocess.TimeoutExpired:
            durum, detay = "HATA", "zaman aşımı"
        sonuc.append((goreli, durum, detay, time.time() - t0))

    genislik = max((len(str(s[0])) for s in sonuc), default=10)
    for g, d, det, sure in sonuc:
        print(f"{str(g):<{genislik}}  {d:<8} {sure:6.1f} sn  {det}")
    hatalar = [s for s in sonuc if s[1] == "HATA"]
    print(f"\nToplam {len(sonuc)} dosya · {sum(s[1] == 'GEÇTİ' for s in sonuc)} geçti · "
          f"{len(hatalar)} hata · {sum(s[1] == 'ATLANDI' for s in sonuc)} atlandı")
    return 1 if hatalar else 0


if __name__ == "__main__":
    raise SystemExit(main())
