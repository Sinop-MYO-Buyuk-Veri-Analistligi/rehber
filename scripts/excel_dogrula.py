"""Excel dosyalarındaki formülleri LibreOffice ile yeniden hesaplatıp sonuçlarını yazdırır.

Kullanım: python scripts/excel_dogrula.py dosya.xlsx [Sayfa!A1 Sayfa!B2 ...]
Gerekli: LibreOffice (soffice) ve openpyxl. Excel'in kendisi olmadan formülleri doğrulamak içindir.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import load_workbook


def main() -> int:
    kaynak = Path(sys.argv[1]).resolve()
    hucreler = sys.argv[2:]
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        print("LibreOffice bulunamadı.")
        return 1
    with tempfile.TemporaryDirectory() as gecici:
        subprocess.run([soffice, "--headless", "--calc", "--convert-to", "xlsx", "--outdir", gecici, str(kaynak)],
                       check=True, capture_output=True)
        wb = load_workbook(Path(gecici) / kaynak.name, data_only=True)
        hatali = 0
        for ws in wb.worksheets:
            for satir in ws.iter_rows():
                for h in satir:
                    if isinstance(h.value, str) and h.value.startswith(("#", "Err:")):
                        print(f"HATA {ws.title}!{h.coordinate}: {h.value}")
                        hatali += 1
        for adres in hucreler:
            sayfa, hucre = adres.split("!")
            print(f"{adres} = {wb[sayfa][hucre].value}")
    return 1 if hatali else 0


if __name__ == "__main__":
    raise SystemExit(main())
