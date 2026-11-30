"""Tüm sayfalardaki "Kaynaklar" bölümlerini birleştirip docs/kaynaklar/kaynakca.md üretir.

- Aynı kaynak birden fazla sayfada geçiyorsa tek kayıt olarak, kullanan sayfalarla birlikte listelenir.
- Kaynaklar üç gruba ayrılır: akademik, resmî/sektörel, uygulayıcı deneyimi.
- 2016'dan eski yıllı kaynaklar ekrana uyarı olarak yazdırılır (rehberin kaynak ilkesi 2016–2026).

Kullanım (depo kökünden):
    python scripts/kaynakca_uret.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ortak import DOCS, baglantilari_tasi, sayfa_etiketi, tr_kucuk, tr_sirala_anahtari  # noqa: E402

HEDEF = DOCS / "kaynaklar" / "kaynakca.md"
URETILEN = {HEDEF, DOCS / "kaynaklar" / "sozluk.md"}

GRUPLAR = {
    "akademik": "Akademik yayınlar ve kitaplar",
    "resmi": "Resmî belgeler, sektörel kaynaklar ve dokümantasyon",
    "uygulayici": "Uygulayıcı deneyimi",
}


def grup_belirle(baslik: str | None, kayit: str) -> str:
    if baslik:
        b = tr_kucuk(baslik)
        if "akademik" in b:
            return "akademik"
        if "uygulayıcı" in b or "deneyim" in b:
            return "uygulayici"
        if "sektör" in b or "resm" in b or "doküman" in b:
            return "resmi"
    k = tr_kucuk(kayit)
    if any(s in k for s in ("manning", "o'reilly", ", inc.", "huyenchip", "little, brown", "apress", "packt")):
        return "uygulayici"
    if any(s in k for s in ("doi.org", "arxiv", "aclanthology", "proceedings", "journal", "neurips",
                            "sigmod", "cidr", "science,", "communications of the acm", "press")):
        return "akademik"
    return "resmi"


def sayfalar() -> list[Path]:
    tum = sorted(DOCS.rglob("*.md"))
    return [s for s in tum if s not in URETILEN]


def normal_anahtar(kayit: str) -> str:
    url = re.search(r"https?://[^\s>)]+", kayit)
    if url:
        return url.group(0).rstrip("/.").lower()
    return re.sub(r"\W+", " ", tr_kucuk(kayit)).strip()


kayitlar: dict[str, dict] = {}
uyarilar: list[str] = []

for sayfa in sayfalar():
    metin = sayfa.read_text(encoding="utf-8")
    eslesme = re.search(r"^## (?:\d+\. )?Kaynaklar.*$", metin, re.M)
    if not eslesme:
        continue
    bolum_metni = metin[eslesme.end():]
    sonraki = re.search(r"^## ", bolum_metni, re.M)
    if sonraki:
        bolum_metni = bolum_metni[:sonraki.start()]

    etiket = sayfa_etiketi(sayfa)
    yol = (Path("..") / sayfa.relative_to(DOCS)).as_posix()
    baslik = None
    for satir in bolum_metni.splitlines():
        s = satir.strip()
        alt_baslik = re.fullmatch(r"\*\*(.+?)\*\*:?", s)
        if alt_baslik:
            baslik = alt_baslik.group(1)
            continue
        if not s.startswith("- "):
            continue
        kayit = baglantilari_tasi(s[2:].strip(), sayfa, HEDEF)
        anahtar = normal_anahtar(kayit)
        k = kayitlar.setdefault(anahtar, {"metin": kayit, "grup": grup_belirle(baslik, kayit), "sayfalar": []})
        if (etiket, yol) not in k["sayfalar"]:
            k["sayfalar"].append((etiket, yol))
        yil = re.search(r"\((\d{4})", kayit)
        if yil and int(yil.group(1)) < 2016:
            uyarilar.append(f"{etiket}: {kayit[:100]}")

cikti = [
    "---",
    "title: Kaynakça (2016–2026)",
    "description: Rehberdeki tüm sayfalarda kullanılan akademik, resmî, sektörel ve uygulayıcı kaynakların birleşik listesi.",
    "---",
    "",
    "# Kaynakça (2016–2026)",
    "",
    '<div class="kisaca" markdown>',
    f'<div class="etiketler"><span class="ana">{len(kayitlar)} kaynak</span><span>2016–2026</span><span>APA 7</span></div>',
    "",
    "- Rehberdeki tüm sayfaların kaynak bölümlerinden **otomatik olarak** derlenir; her kaynağın yanında onu kullanan sayfalar listelenir.",
    "- Akademik yayınlar, resmî belgeler, sektör raporları ve uygulayıcı deneyimi üç grupta toplanır.",
    "- Akademik çalışmalarınızda APA 7 biçimini kullanabilirsiniz: *Yazar, A. A. (Yıl). Başlık. Yayıncı. https://doi.org/...*",
    "</div>",
    "",
    '??? info "Kaynak ilkesi"',
    "    İçerik, **2016–2026** döneminin akademik yayınlarına, resmî belgelere, sektör raporlarına ve uygulayıcıların "
    "deneyimlerine dayanır. Yazılım belgeleri ve mevzuat gibi sürekli güncellenen kaynaklar en güncel sürümleriyle "
    "verilmiştir. Daha eski klasik eserler yalnızca güncel baskıları üzerinden anılmıştır.",
]

for grup, ad in GRUPLAR.items():
    secilen = [k for k in kayitlar.values() if k["grup"] == grup]
    if not secilen:
        continue
    secilen.sort(key=lambda k: tr_sirala_anahtari(k["metin"]))
    cikti += ["", f"## {ad}", "", f'??? quote "{len(secilen)} kaynağı göster"', ""]
    for k in secilen:
        nerede = ", ".join(f"[{e}]({y})" for e, y in k["sayfalar"])
        cikti.append(f"    - {k['metin']} <small>· {nerede}</small>")

cikti += ["", "<small>Bu sayfa `scripts/kaynakca_uret.py` ile üretilir; doğrudan düzenlemeyin.</small>", ""]
HEDEF.write_text("\n".join(cikti), encoding="utf-8")

print(f"{len(kayitlar)} benzersiz kaynak -> {HEDEF.relative_to(DOCS.parent)}")
for grup, ad in GRUPLAR.items():
    print(f"  {ad}: {sum(1 for k in kayitlar.values() if k['grup'] == grup)}")
if uyarilar:
    print("\nUYARI: 2016'dan eski yıllı kaynaklar:")
    for u in uyarilar:
        print("  -", u)
