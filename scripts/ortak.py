"""Site üretici betiklerinin (sözlük, kaynakça) ortak yardımcıları."""

from __future__ import annotations

import posixpath
import re
from pathlib import Path

KOK = Path(__file__).resolve().parents[1]
DOCS = KOK / "docs"

TR_ALFABE = "abcçdefgğhıijklmnoöpqrsştuüvwxyz"
_SIRA = {harf: i for i, harf in enumerate(TR_ALFABE)}


def tr_kucuk(metin: str) -> str:
    """Türkçe kurallarıyla küçük harfe çevirir (I -> ı, İ -> i)."""
    return metin.replace("I", "ı").replace("İ", "i").lower()


def tr_sirala_anahtari(metin: str) -> list[tuple[int, int | str]]:
    """Türk alfabesine göre sıralama anahtarı. Biçim işaretleri (**, `, *) yok sayılır."""
    temiz = re.sub(r"[*`_\[\]]", "", metin).strip()
    anahtar: list[tuple[int, int | str]] = []
    for harf in tr_kucuk(temiz):
        if harf in _SIRA:
            anahtar.append((1, _SIRA[harf]))
        elif harf.isdigit():
            anahtar.append((0, harf))
        elif harf.isspace():
            anahtar.append((0, " "))
        # Noktalama işaretleri sıralamayı etkilemez
    return anahtar


def bas_harf(metin: str) -> str:
    temiz = re.sub(r"[^0-9A-Za-zÇĞİÖŞÜçğıöşü]", "", metin)
    if not temiz:
        return "#"
    harf = temiz[0]
    if harf.isdigit():
        return "0–9"
    return {"i": "İ", "ı": "I"}.get(harf, harf.upper())


def sayfa_listesi() -> list[Path]:
    """Ders sayfaları yarıyıl ve ders koduna göre sıralı."""
    return sorted((DOCS / "dersler").glob("*-yariyil/*.md"))


def bolum(metin: str, baslik_deseni: str) -> str:
    """'## ...' başlığı desene uyan bölümün metnini (bir sonraki '## ' başlığına kadar) döndürür."""
    satirlar = metin.splitlines()
    toplanan: list[str] = []
    icinde = False
    for satir in satirlar:
        if satir.startswith("## "):
            if icinde:
                break
            if re.search(baslik_deseni, satir):
                icinde = True
                continue
        if icinde:
            toplanan.append(satir)
    return "\n".join(toplanan)


_BAG = re.compile(r"\]\((?!https?://|mailto:|#)([^)\s]+)\)")


def baglantilari_tasi(metin: str, kaynak_sayfa: Path, hedef_sayfa: Path) -> str:
    """Göreli Markdown bağlantılarını, metin başka bir sayfaya taşındığında da çalışacak biçimde yeniden yazar."""
    kaynak_dizin = kaynak_sayfa.parent.relative_to(DOCS).as_posix()
    hedef_dizin = hedef_sayfa.parent.relative_to(DOCS).as_posix()

    def degistir(eslesme: re.Match[str]) -> str:
        yol, _, capa = eslesme.group(1).partition("#")
        mutlak = posixpath.normpath(posixpath.join(kaynak_dizin, yol))
        yeni = posixpath.relpath(mutlak, hedef_dizin)
        return f"]({yeni}{'#' + capa if capa else ''})"

    return _BAG.sub(degistir, metin)


def sayfa_etiketi(sayfa: Path) -> str:
    """Ders sayfası için ders kodu (BVA104), diğer sayfalar için başlık."""
    ad = sayfa.stem
    eslesme = re.match(r"(bva\d{3}|yd\d{3})", ad)
    if eslesme:
        return eslesme.group(1).upper()
    metin = sayfa.read_text(encoding="utf-8")
    baslik = re.search(r"^title:\s*(.+)$", metin, re.M)
    return baslik.group(1).strip() if baslik else ad
