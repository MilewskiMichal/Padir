#!/usr/bin/env python3
"""Strona 1212 /materialy-do-grawerowania/: nowa treść w układzie .pdw (hub materiałów).

Treść powstaje w pages/szkice/landingi/ (tresci/materialy.json -> materialy/strona.html)
i do akceptacji leży jako osobny szkic (id w strony-id.json pod kluczem „materialy”).
Ten skrypt przenosi ją na opublikowaną stronę 1212: adres, tytuł i pola Yoast zostają,
zmienia się treść i szablon (page-no-title, bo nowy układ ma własny nagłówek h1).

Uruchamiać po publikacji landingów materiałów (dzieci 1212). Bez nich sprawdzarka
w trybie produkcyjnym zatrzyma zapis, bo karty linkowałyby do szkiców.

    python3 materialy_publikacja.py            # próba na sucho (sprawdzarka z --szkic)
    python3 materialy_publikacja.py --wdroz    # zapis (sprawdzarka produkcyjna)

Po zapisie: sprawdzić serwowaną stronę z ?odswiez=, potem przenieść szkic huba do kosza.
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, WORDPRESS)
from wp import call  # noqa: E402

STRONA = 1212
PLIK = os.path.join(WORDPRESS, "pages", "szkice", "landingi", "materialy", "strona.html")
SPRAWDZARKA = os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py")
# pierwsza kopia (sprzed nowej treści z 07.12) zostaje; każdy kolejny zapis ma własną kopię z datą
KOPIA_PIERWSZA = os.path.join(HERE, "backup-1212-przed-nowa-strona.json")
SZABLON = "page-no-title"


def main(na_sucho=True):
    tresc = open(PLIK, encoding="utf-8").read()
    flagi = ["--szkic"] if na_sucho else []
    w = subprocess.run([sys.executable, "-I", SPRAWDZARKA, PLIK, "--json"] + flagi, capture_output=True, text=True)
    wynik = json.loads(w.stdout)
    st, p = call("GET", f"/wp/v2/pages/{STRONA}?context=edit&_fields=id,link,status,template,title,content")
    if st != 200 or p["status"] != "publish":
        sys.exit(f"PRZERYWAM: strona {STRONA} niedostępna albo nieopublikowana ({st})")
    print(f"strona {STRONA}: {p['link']}  ({p['title']['raw']})")
    print(f"  treść: {len(p['content']['raw'])} -> {len(tresc)} znaków, szablon: {p['template'] or 'domyślny'} -> {SZABLON}")
    print(f"  sprawdzarka{' (--szkic)' if na_sucho else ' (produkcyjna)'}: {len(wynik['bledy'])} błędów, "
          f"{len(wynik['ostrzezenia'])} ostrzeżeń, miejsc na zdjęcia: {wynik['info'].get('miejsc_na_zdjecia')}")
    for b in wynik["bledy"]:
        print("    ✗", b["opis"][:150])
    if wynik["bledy"]:
        sys.exit("PRZERYWAM: sprawdzarka zgłasza błędy (czy landingi materiałów są opublikowane?)")
    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    kopia = KOPIA_PIERWSZA if not os.path.exists(KOPIA_PIERWSZA) else os.path.join(
        HERE, time.strftime("backup-1212-przed-zapisem-%Y%m%d-%H%M.json"))
    json.dump({"id": STRONA, "template": p["template"], "content": p["content"]["raw"]},
              open(kopia, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"  kopia: {os.path.basename(kopia)}")
    st2, r = call("POST", f"/wp/v2/pages/{STRONA}", body={"content": tresc, "template": SZABLON})
    print(f"zapis: HTTP {st2}")
    if st2 != 200:
        print(json.dumps(r, ensure_ascii=False)[:400])
        sys.exit(1)
    st3, po = call("GET", f"/wp/v2/pages/{STRONA}?context=edit&_fields=content,status,template")
    print(f"  status: {po['status']}, szablon: {po['template']}, treść zgodna z plikiem: {po['content']['raw'] == tresc}")
    print(f"  sprawdź serwowaną stronę: {p['link']}?odswiez=1")


if __name__ == "__main__":
    main(na_sucho="--wdroz" not in sys.argv)
