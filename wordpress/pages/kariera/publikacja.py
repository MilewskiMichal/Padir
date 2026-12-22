#!/usr/bin/env python3
"""Zapisuje stronę „Kariera” (/kariera/) w WordPressie.

    python3 publikacja.py           # próba na sucho
    python3 publikacja.py --szkic   # zapis jako szkic (tylko gdy strona nie jest opublikowana)
    python3 publikacja.py --wdroz   # zapis i publikacja

Przed zapisem: sprawdz_szkic.py --bez-formularza (0 błędów) i kopia poprzedniej wersji
w backup-<id>-<data>.json. Po zapisie: GET i porównanie z plikiem, a po publikacji
kontrola serwowanej strony tak, jak widzi ją odwiedzający.
"""
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, WORDPRESS)
import wp  # noqa: E402
from wp import call  # noqa: E402


def sprawdz_serwowana(adres, d):
    """Pobiera stronę bez parametru, jak odwiedzający. LiteSpeed może jeszcze trzymać 404 sprzed publikacji."""
    h = None
    for p in range(4):
        time.sleep(3)
        try:
            with wp._otwieracz.open(urllib.request.Request(adres, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as o:
                h = o.read().decode("utf-8", "replace")
                print(f"serwowana: HTTP {o.status}, cache={o.headers.get('x-litespeed-cache', '-')}")
                break
        except urllib.error.HTTPError as e:
            print(f"serwowana: HTTP {e.code}, cache={e.headers.get('x-litespeed-cache', '-')}")
    if h is None:
        sys.exit("UWAGA: strona zapisana, ale serwer jej jeszcze nie podaje (menu_kariera.py czyści cały cache)")
    tekst = h.replace("\u00a0", " ").replace("&nbsp;", " ")  # nb() wstawia twarde spacje
    wynik = {"nagłówek": d["hero"]["h1"] in tekst, "telefon": d["telefon"] in tekst,
             "ogłoszenia": all(o["temat_maila"] in tekst for o in d["ogloszenia"]),
             "bez noindex": "noindex" not in h.split("</head>")[0], "bez półpauz": "–" not in h.split('class="pdw"', 1)[-1].split("</main>")[0]}
    print(f"  {wynik}")
    if not all(wynik.values()):
        sys.exit("UWAGA: serwowana strona nie ma wszystkiego, co powinna")


def main():
    d = json.load(open(os.path.join(HERE, "tresc.json"), encoding="utf-8"))
    plik = os.path.join(HERE, "strona.html")
    tresc = open(plik, encoding="utf-8").read()
    w = subprocess.run([sys.executable, "-I", os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py"),
                        plik, "--bez-formularza"], capture_output=True, text=True)
    print(w.stdout.strip())
    if w.returncode:
        sys.exit("PRZERYWAM: sprawdzarka zgłasza błędy.")

    st, r = call("GET", f"/wp/v2/pages?slug={d['slug']}&status=draft,pending,private,publish,future"
                        "&context=edit&_fields=id,slug,status,parent,title,template,content")
    if st != 200:
        sys.exit(f"nie sprawdziłem, czy strona istnieje: HTTP {st}")
    p = next((x for x in r if x["parent"] == 0), None)
    print(f"strona: {p['id']} [{p['status']}]" if p else "strony jeszcze nie ma, zostanie założona")
    status = "publish" if "--wdroz" in sys.argv else "draft" if "--szkic" in sys.argv else None
    if not status:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    if status == "draft" and p and p["status"] == "publish":
        sys.exit("PRZERYWAM: strona jest opublikowana, --szkic by ją zdjął")
    if p:
        kopia = os.path.join(HERE, time.strftime(f"backup-{p['id']}-%Y%m%d-%H%M%S.json"))
        json.dump({"id": p["id"], "status": p["status"], "title": p["title"]["raw"], "content": p["content"]["raw"]},
                  open(kopia, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"kopia: {os.path.basename(kopia)}")
    cialo = {"title": d["tytul"], "slug": d["slug"], "status": status, "template": "page-no-title",
             "content": tresc, "comment_status": "closed", "ping_status": "closed"}
    st, r = call("POST", f"/wp/v2/pages/{p['id']}" if p else "/wp/v2/pages", body=cialo)
    if st not in (200, 201):
        sys.exit(f"zapis nieudany: HTTP {st} {json.dumps(r, ensure_ascii=False)[:400]}")
    st, po = call("GET", f"/wp/v2/pages/{r['id']}?context=edit&_fields=id,slug,status,link,title,template,content")
    zgodne = {"status": po["status"] == status, "slug": po["slug"] == d["slug"], "tytuł": po["title"]["raw"] == d["tytul"],
              "szablon": po["template"] == "page-no-title", "treść": po["content"]["raw"].strip() == tresc.strip()}
    print(f"zapis: id {po['id']}, {po['status']}, {po['link']}\n  zgodność z plikiem: {zgodne}")
    json.dump({"id": po["id"], "slug": po["slug"]}, open(os.path.join(HERE, "strona-id.json"), "w"), indent=1)
    if not all(zgodne.values()):
        sys.exit("UWAGA: zapisana strona różni się od pliku")
    if status == "publish":
        sprawdz_serwowana(po["link"], d)


if __name__ == "__main__":
    main()
