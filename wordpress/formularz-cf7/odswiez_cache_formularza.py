#!/usr/bin/env python3
"""Czyści cache LiteSpeed stron z formularzem 480 po zmianie samego formularza.

Zmiana formularza w CF7 nie czyści cache stron, a LiteSpeed trzyma strony do 7 dni
(max-age=604800). Ten skrypt zapisuje każdą opublikowaną stronę z formularzem bez żadnej
zmiany (POST z pustą treścią żądania): WordPress wywołuje save_post, a LiteSpeed czyści
cache tej strony (i według reguł także stronę główną). Treść, tytuł i szablon zostają.

    python3 odswiez_cache_formularza.py           # próba na sucho: lista stron
    python3 odswiez_cache_formularza.py --wdroz   # zapis bez zmian + sprawdzenie

Kopia: zamiast treści (bez zmian) zapisujemy skrót SHA-256 treści każdej strony
w backup-cache-formularza-<data>.json i po zapisie porównujemy skrót z nowym.
Potem sprawdza serwowane strony BEZ parametru, czyli tak jak odwiedzający,
czy formularz ma już pole pliku (ZNAK).
"""
import hashlib
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import wp  # noqa: E402
from wp import call  # noqa: E402

ZNAK = 'name="plik-zalacznik"'
FORMULARZ = ('contact-form-7 id="480"', 'contact-form-7 id="a8bd5e2"')
STRONA_GLOWNA = "https://grawerowanie-laserowe.pl/"


def strony_z_formularzem():
    wynik = []
    for strona in range(1, 6):
        st, r = call("GET", f"/wp/v2/pages?per_page=100&page={strona}&status=publish&context=edit&_fields=id,link,modified,content")
        if st != 200 or not r:
            break
        for x in r:
            c = x["content"]["raw"]
            if any(f in c for f in FORMULARZ):
                wynik.append({"id": x["id"], "link": x["link"], "modified": x["modified"],
                              "sha": hashlib.sha256(c.encode("utf-8")).hexdigest()})
        if len(r) < 100:
            break
    return sorted(wynik, key=lambda x: x["id"])


def serwowana(u):
    q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    with wp._otwieracz.open(q, timeout=90) as o:
        return o.headers.get("x-litespeed-cache", "-"), o.read().decode("utf-8", "replace")


def main(na_sucho=True):
    strony = strony_z_formularzem()
    print(f"opublikowane strony z formularzem: {len(strony)}")
    for s in strony:
        print(f"  {s['id']:>5}  {s['link']}")
    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    kopia = os.path.join(HERE, time.strftime("backup-cache-formularza-%Y%m%d-%H%M.json"))
    json.dump(strony, open(kopia, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"kopia (skróty treści): {os.path.basename(kopia)}")
    bledy = 0
    for s in strony:
        st, r = call("POST", f"/wp/v2/pages/{s['id']}", body={})
        st2, po = call("GET", f"/wp/v2/pages/{s['id']}?context=edit&_fields=status,content")
        sha = hashlib.sha256(po["content"]["raw"].encode("utf-8")).hexdigest()
        ok = st == 200 and po["status"] == "publish" and sha == s["sha"]
        bledy += not ok
        print(f"  {s['id']:>5} zapis {st}, status {po['status']}, treść bez zmian: {sha == s['sha']}")
    time.sleep(5)
    print("\nserwowane strony (bez parametru, jak odwiedzający):")
    for u in [s["link"] for s in strony] + [STRONA_GLOWNA]:
        cache, h = serwowana(u)
        jest = ZNAK in h
        bledy += not jest
        print(f"  {'OK ' if jest else 'BRAK'} cache={cache:<5} {u}")
    if bledy:
        sys.exit(f"\nUWAGA: {bledy} problemów, patrz wyżej")


if __name__ == "__main__":
    main(na_sucho="--wdroz" not in sys.argv)
