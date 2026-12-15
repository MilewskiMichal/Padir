#!/usr/bin/env python3
"""Strona 2264 /uslugi-dla-przemyslu/: „obróbka skrawaniem 3- i 5-osiowa” -> „3-osiowa”.

Uwaga Kariny z Padiru (15.12.2026) do bloku „Frezowanie CNC” tej strony: „3D tylko mamy”,
czyli frezujemy tylko w 3 osiach. Skrypt zmienia wyłącznie ten zwrot (wszystkie wystąpienia
w treści strony), nic poza nim.

    python3 frezowanie_3_osie.py            # próba na sucho
    python3 frezowanie_3_osie.py --wdroz
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, WORDPRESS)
from wp import call, _otwieracz  # noqa: E402

STRONA = 2264
STARE, NOWE = "3- i 5-osiowa", "3-osiowa"
KOPIA = os.path.join(HERE, "backup-2264-przed-3-osiami.json")
SPRAWDZARKA = os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py")


def main(wdroz):
    st, p = call("GET", f"/wp/v2/pages/{STRONA}?context=edit&_fields=id,status,link,modified,content")
    stara = p["content"]["raw"]
    ile = stara.count(STARE)
    nowa = stara.replace(STARE, NOWE)
    print(f"strona {STRONA} [{p['status']}] {p['link']}: „{STARE}” x{ile} -> „{NOWE}”, "
          f"inne „5-osiow”: {nowa.count('5-osiow')}")
    if ile == 0:
        print("nic do zmiany")
        return
    if "5-osiow" in nowa:
        sys.exit("PRZERYWAM: zostało inne sformułowanie z „5-osiow”, sprawdź ręcznie")
    def bledy(tresc):
        plik = os.path.join(HERE, "_tmp-2264.html")
        open(plik, "w", encoding="utf-8").write(tresc)
        w = subprocess.run([sys.executable, "-I", SPRAWDZARKA, plik, "--pdl", "--json"], capture_output=True, text=True)
        os.remove(plik)
        return [b["opis"] for b in json.loads(w.stdout)["bledy"]]
    # Żywa strona ma błędy sprawdzarki sprzed tej zmiany (zdjęcia w hero bez eager, kotwica #uslugi).
    # Zmieniamy tylko trzy słowa, więc warunek: zmiana nie dokłada żadnego nowego błędu.
    przed, po = bledy(stara), bledy(nowa)
    nowe = [b for b in po if b not in przed]
    print(f"  sprawdzarka produkcyjna --pdl: przed zmianą {len(przed)} błędów, po zmianie {len(po)}, nowych {len(nowe)}")
    for b in przed:
        print("   (wcześniejszy)", b[:150])
    for b in nowe:
        print("   ✗ NOWY:", b[:150])
    if nowe:
        sys.exit("PRZERYWAM: zmiana dokłada błędy")
    if not wdroz:
        print("(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    json.dump({"id": STRONA, "modified": p["modified"], "content": stara},
              open(KOPIA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    st, r = call("POST", f"/wp/v2/pages/{STRONA}", body={"content": nowa})
    if st != 200:
        sys.exit(f"ALARM: zapis HTTP {st}: {str(r)[:300]}")
    st2, po = call("GET", f"/wp/v2/pages/{STRONA}?context=edit&_fields=content,status")
    print(f"zapis: HTTP {st}, status {po['status']}, treść zgodna: {po['content']['raw'] == nowa}, "
          f"kopia: {os.path.basename(KOPIA)}")
    if po["content"]["raw"] != nowa or po["status"] != "publish":
        sys.exit("ALARM: treść albo status po zapisie różnią się od zamierzonych (kopia: " + os.path.basename(KOPIA) + ")")
    with _otwieracz.open(f"{p['link']}?odswiez={int(time.time())}", timeout=60) as r:
        h = r.read().decode("utf-8", "replace")
        print(f"  serwowana: HTTP {r.status}, „5-osiow”: {h.count('5-osiow')}, „3-osiowa”: {h.count('3-osiowa')}")


if __name__ == "__main__":
    main("--wdroz" in sys.argv)
