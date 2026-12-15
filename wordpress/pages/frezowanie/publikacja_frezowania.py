#!/usr/bin/env python3
"""Publikacja nowej strony Frezowanie CNC: treść szkicu 2585 trafia na stronę 1011 (/frezowanie-cnc/).

Zgoda: 15.12.2026, Michał przekazał uwagi Kariny z Padiru do szkicu („popraw i opublikuj tę stronę”).
Poprawki Kariny są już w szkicu (pages/szkice/frezowanie/strona.html, zapisany jako 2585):
  - karta „Pojedyncze sztuki i prototypy” bez zdania „Jeśli się pomylimy, poprawimy element.”,
  - „Dlaczego Padir” i „Laser i frez razem” z tekstem Kariny (półpauzy zamienione na kropkę
    i przecinek, bo serwis ich nie używa), nagłówek „Nośnik z frezarki CNC, front z lasera”,
  - frezujemy tylko w 3 osiach („3D tylko mamy”).
Ciemne bloki szkicu zmienione z czerni na granat #16264D (decyzja zleceniodawcy z 18.11.2026).

Strona 1011 zostaje tą samą stroną: adres, tytuł, obrazek wyróżniający i ustawienia Yoast
bez zmian. Zmienia się treść i szablon (page-no-title jak 1019 i 456, bo nowy układ ma własny h1).
Dane strukturalne: szkic ma na końcu własny, nowy blok JSON-LD Service (ten sam @id). Zastępuje on
stary blok z 1011 (5 osi, aluminium, mosiądz, protokół pomiarowy, niepotwierdzone), więc starego
NIE przenosimy (szkice/frezowanie/tresc.md, sekcja 12).

    python3 publikacja_frezowania.py            # próba na sucho
    python3 publikacja_frezowania.py --wdroz
"""
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, WORDPRESS)
from wp import call, _otwieracz  # noqa: E402

SZKIC, STRONA = 2585, 1011
SZABLON = "page-no-title"
PLIK = os.path.join(WORDPRESS, "pages", "szkice", "frezowanie", "strona.html")
KOPIA = os.path.join(HERE, "backup-1011-przed-publikacja-nowej-strony.json")
SPRAWDZARKA = os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py")
LD = re.compile(r'<!-- wp:html -->\s*<script type="application/ld\+json"[^>]*>.*?</script>\s*<!-- /wp:html -->', re.S)


def sprawdz(tresc):
    plik = os.path.join(HERE, "_tmp-1011.html")
    open(plik, "w", encoding="utf-8").write(tresc)
    w = subprocess.run([sys.executable, "-I", SPRAWDZARKA, plik, "--json"], capture_output=True, text=True)
    os.remove(plik)
    wynik = json.loads(w.stdout)
    return [b["opis"] for b in wynik["bledy"]], [o["opis"] for o in wynik.get("ostrzezenia", [])]


def main(wdroz):
    tresc = open(PLIK, encoding="utf-8").read()
    st, szkic = call("GET", f"/wp/v2/pages/{SZKIC}?context=edit&_fields=status,content")
    if szkic["content"]["raw"] != tresc:
        sys.exit(f"szkic {SZKIC} w WordPressie różni się od {PLIK}; najpierw szkic_wdroz.py frezowanie --wdroz")
    for zle in ("5-osiow", "Jeśli się pomylimy", "—", "–"):
        if zle in tresc:
            sys.exit(f"w treści zostało „{zle}”")

    st, stara = call("GET", f"/wp/v2/pages/{STRONA}?context=edit"
                            "&_fields=id,status,slug,link,parent,template,title,featured_media,modified,content")
    if stara["status"] != "publish":
        sys.exit(f"strona {STRONA} ma status {stara['status']}")
    stary_ld = LD.findall(stara["content"]["raw"])
    nowy_ld = LD.findall(tresc)
    if len(nowy_ld) != 1 or '"@type":"Service"' not in nowy_ld[0] or tresc.count("application/ld+json") != 1:
        sys.exit("oczekiwałem w nowej treści dokładnie 1 bloku JSON-LD Service")
    print(f"  JSON-LD: stary blok na {STRONA}: {len(stary_ld)} (nie przenosimy), nowy w treści szkicu: 1")
    bledy, ostrz = sprawdz(tresc)
    print(f"strona {STRONA} [{stara['status']}] {stara['link']}: tytuł {stara['title']['raw']!r}, "
          f"szablon {stara['template']} -> {SZABLON}, treść {len(stara['content']['raw'])} -> {len(tresc)} znaków")
    print(f"  sprawdzarka produkcyjna: {len(bledy)} błędów, {len(ostrz)} ostrzeżeń")
    for b in bledy + ostrz:
        print("   ", b[:160])
    if bledy:
        sys.exit("sprawdzarka zgłasza błędy, nic nie zapisuję")
    if not wdroz:
        print("próba na sucho, nic nie zapisano")
        return

    json.dump({"id": STRONA, "modified": stara["modified"], "template": stara["template"],
               "title": stara["title"]["raw"], "featured_media": stara["featured_media"],
               "content_raw": stara["content"]["raw"]}, open(KOPIA, "w", encoding="utf-8"), ensure_ascii=False)
    print("  kopia:", os.path.basename(KOPIA))
    st, r = call("POST", f"/wp/v2/pages/{STRONA}", {"content": tresc, "template": SZABLON})
    print("zapis: HTTP", st)
    if st != 200:
        sys.exit(json.dumps(r, ensure_ascii=False)[:400])
    st, po = call("GET", f"/wp/v2/pages/{STRONA}?context=edit&_fields=status,slug,template,title,content,link")
    zgodna = po["content"]["raw"] == tresc
    print(f"  po zapisie: {po['status']} {po['link']} szablon={po['template']} tytuł={po['title']['raw']!r} "
          f"treść zgodna={zgodna}")
    if not zgodna or po["status"] != "publish" or po["template"] != SZABLON:
        sys.exit("ALARM: strona po zapisie różni się od zamierzonej (kopia: " + os.path.basename(KOPIA) + ")")
    with _otwieracz.open(f"{po['link']}?odswiez={int(time.time())}", timeout=60) as r:
        h = r.read().decode("utf-8", "replace")
        print(f"  serwowana: HTTP {r.status}, h1 nowej strony: {'Frezowanie CNC' in h and '<h1' in h}, "
              f"„5-osiowa”: {'5-osiow' in h}, „Jeśli się pomylimy”: {'Jeśli się pomylimy' in h}")


if __name__ == "__main__":
    main("--wdroz" in sys.argv)
