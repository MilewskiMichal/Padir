#!/usr/bin/env python3
"""Dodaje pozycję „Kariera” do menu serwisu (wp_navigation 4), zaraz po „Blog”.

    python3 menu_kariera.py           # próba na sucho
    python3 menu_kariera.py --wdroz   # kopia, zapis, czyszczenie cache i kontrola stron

Menu jest na każdej stronie, a LiteSpeed trzyma strony 7 dni. Po zapisie menu skrypt
zapisuje bez zmian jedną kategorię (ta sama nazwa): hook edit_terms jest na domyślnej
liście LiteSpeed „Purge All Hooks”, więc czyści cały cache bez ruszania dat stron i wpisów.
Potem sprawdza serwowane strony bez parametru, czyli tak, jak widzi je odwiedzający.
"""
import json
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import wp  # noqa: E402
from wp import call  # noqa: E402

MENU = 4
ADRES = "https://grawerowanie-laserowe.pl/kariera/"
PO = ('<!-- wp:navigation-link {"label":"Blog","type":"page","id":18,'
      '"url":"https://grawerowanie-laserowe.pl/blog/","kind":"post-type"} /-->')


def serwowana(u):
    for p in range(3):
        try:
            q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            with wp._otwieracz.open(q, timeout=60) as o:
                h = o.read().decode("utf-8", "replace")
                # bez <head>: na samej stronie Kariera ten sam href jest w linku canonical
                pasek = h.split("</head>", 1)[-1].split("</header>")[0]
                return u, o.headers.get("x-litespeed-cache", "-"), f'href="{ADRES}"' in pasek, "pdn-pasek" in h
        except Exception as e:
            blad = str(e)
            time.sleep(2 ** p)
    return u, blad, False, True


def sprawdz():
    linki = ["https://grawerowanie-laserowe.pl/"]
    for typ in ("pages", "posts"):
        st, r = call("GET", f"/wp/v2/{typ}?per_page=100&status=publish&_fields=link")
        linki += [x["link"] for x in r]
    with ThreadPoolExecutor(4) as ex:
        wyniki = list(ex.map(serwowana, linki))
    brak = [w for w in wyniki if w[3] and not w[2]]
    bez_paska = [w[0] for w in wyniki if not w[3]]
    print(f"strony: {len(wyniki)}, z pozycją Kariera w menu: {sum(w[2] for w in wyniki)}, bez niej: {len(brak)}, "
          f"bez wspólnego paska: {bez_paska}")
    for w in brak:
        print("  BRAK", w[0], w[1])
    return not brak


def main():
    if "--sprawdz" in sys.argv:
        sys.exit(0 if sprawdz() else 1)
    st, s = call("GET", "/wp/v2/pages?slug=kariera&status=publish,draft&context=edit&_fields=id,status,link,parent")
    if st != 200 or len(s) != 1:
        sys.exit(f"nie znalazłem strony Kariera: HTTP {st}")
    s = s[0]
    st, m = call("GET", f"/wp/v2/navigation/{MENU}?context=edit")
    stare = m["content"]["raw"]
    if ADRES in stare:
        sys.exit("pozycja Kariera jest już w menu")
    if stare.count(PO) != 1:
        sys.exit("nie znalazłem w menu pozycji Blog w znanej postaci, przerywam")
    pozycja = (f'<!-- wp:navigation-link {{"label":"Kariera","type":"page","id":{s["id"]},'
               f'"url":"{ADRES}","kind":"post-type"}} /-->')
    nowe = stare.replace(PO, PO + "\n\n" + pozycja)
    print(f"strona {s['id']} [{s['status']}] {s['link']}\nnowa pozycja po „Blog”: {pozycja}")
    if "--wdroz" not in sys.argv:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    if s["status"] != "publish" or s["link"] != ADRES:
        sys.exit("PRZERYWAM: najpierw opublikuj stronę (publikacja.py --wdroz)")
    kopia = time.strftime("backup-menu-4-%Y%m%d-%H%M%S.json")
    json.dump({"id": MENU, "content": stare}, open(os.path.join(HERE, kopia), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    st, r = call("POST", f"/wp/v2/navigation/{MENU}", body={"content": nowe})
    st2, po = call("GET", f"/wp/v2/navigation/{MENU}?context=edit")
    print(f"kopia: {kopia}\nzapis menu: HTTP {st}, zgodne: {po['content']['raw'] == nowe}, status {po['status']}")
    if po["content"]["raw"] != nowe:
        sys.exit("UWAGA: menu różni się od zamierzonego")
    st, k = call("GET", "/wp/v2/categories?per_page=1&orderby=id&context=edit")
    k = k[0]
    st, r = call("POST", f"/wp/v2/categories/{k['id']}", body={"name": k["name"]})
    bez_zmian = all(r.get(x) == k.get(x) for x in ("name", "slug", "description", "parent"))
    print(f"czyszczenie cache (kategoria {k['id']} zapisana bez zmian: {bez_zmian}): HTTP {st}")
    time.sleep(4)
    if not sprawdz():
        sys.exit(1)


if __name__ == "__main__":
    main()
