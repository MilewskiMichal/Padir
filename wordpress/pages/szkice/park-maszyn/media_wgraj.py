#!/usr/bin/env python3
"""Wgrywa zdjęcia maszyn od producentów do biblioteki mediów (dla szkicu „Park maszyn”).

    python3 -I media_wgraj.py            # próba na sucho: co zostanie wgrane
    python3 -I media_wgraj.py --wdroz    # wgranie

Uruchamiać interpreterem z Pillow (np. venv), z -I: pliki od producentów to dane z zewnątrz.

Źródło: producenci.json, wpis na maszynę:
  {"trotec-sp2000": {"producent": "Trotec Laser", "model": "Trotec SP2000",
                     "plik_lokalny": ".../plik.png", "zrodlo": "adres zdjęcia", "strona_produktu": "...",
                     "zgoda": false, "id": null}}

WGRYWA TYLKO WPISY Z "zgoda": true. Trotec, Kimla i Polska Grupa CNC zastrzegają w regulaminach
stron, że ich zdjęć nie wolno używać bez zgody (sprawdzone 03.12.2026, szczegóły w zgody-producentow.md).
"zgoda" ustawia się ręcznie dopiero po pisemnej zgodzie producenta (data i od kogo w polu "zgoda_od").
Gdy pliku lokalnego już nie ma (katalog roboczy sesji), skrypt pobiera zdjęcie z adresu "zrodlo"
do nowego, pustego katalogu.

Co robi z każdym zdjęciem bez "id":
  1. Otwiera plik (Pillow), kładzie przezroczystość na białe tło, zmniejsza do 1600 px
     dłuższego boku i zapisuje jako JPEG (jakość 85) w katalogu roboczym.
  2. Wgrywa jako padir-park-maszyn-<klucz>-zdjecie-producenta.jpg; tytuł, opis alternatywny
     i podpis mówią wprost, że to zdjęcie producenta, a opis podaje adres źródła.
  3. Zapisuje id w producenci.json i adresy rozmiarów w media.json (dla zbuduj.py).
Niczego nie nadpisuje: wpis z "id" pomija.
"""
import io
import json
import os
import sys
import tempfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, WORDPRESS)
import wp  # noqa: E402
from PIL import Image  # noqa: E402

PRODUCENCI = os.path.join(HERE, "producenci.json")
MEDIA = os.path.join(HERE, "media.json")
ROBOCZY = os.environ.get("PADIR_ROBOCZY", "/tmp/claude-0/-home-user-Padir/0b1fd493-c242-587c-b117-75001e9171f1/scratchpad/park/wgrywane")
MAKS = 1600


def przygotuj(plik, cel):
    im = Image.open(plik)
    im.load()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        tlo = Image.new("RGB", im.size, (255, 255, 255))
        tlo.paste(im, mask=im.split()[-1])
        im = tlo
    else:
        im = im.convert("RGB")
    im.thumbnail((MAKS, MAKS))
    bufor = io.BytesIO()
    im.save(bufor, "JPEG", quality=85, optimize=True, progressive=True)
    open(cel, "wb").write(bufor.getvalue())
    return im.size, bufor.getvalue()


def wgraj(dane, nazwa):
    z = urllib.request.Request(wp.BAZA + "/wp/v2/media", data=dane, method="POST")
    z.add_header("Authorization", wp._naglowek)
    z.add_header("User-Agent", "Mozilla/5.0")
    z.add_header("Content-Type", "image/jpeg")
    z.add_header("Content-Disposition", f'attachment; filename="{nazwa}"')
    with wp._otwieracz.open(z, timeout=180) as r:
        return r.status, json.loads(r.read().decode("utf-8"))


def main(na_sucho=True):
    prod = json.load(open(PRODUCENCI, encoding="utf-8"))
    media = json.load(open(MEDIA, encoding="utf-8")) if os.path.exists(MEDIA) else {}
    os.makedirs(ROBOCZY, exist_ok=True)
    for klucz, p in prod.items():
        if p.get("id"):
            print(f"{klucz:<20} już wgrane: {p['id']}")
            continue
        if not p.get("zgoda"):
            print(f"{klucz:<20} pomijam: brak zgody producenta ({p['producent']})")
            continue
        if not p.get("zrodlo"):
            print(f"{klucz:<20} pomijam: brak zdjęcia (zrodlo)")
            continue
        plik = p.get("plik_lokalny")
        if not plik or not os.path.exists(plik):
            katalog = tempfile.mkdtemp(prefix=f"{klucz}-", dir=ROBOCZY)
            plik = os.path.join(katalog, os.path.basename(p["zrodlo"].split("?")[0]) or "zdjecie")
            with wp._otwieracz.open(urllib.request.Request(p["zrodlo"], headers={"User-Agent": "Mozilla/5.0"}),
                                    timeout=120) as r:
                open(plik, "wb").write(r.read())
        nazwa = f"padir-park-maszyn-{klucz}-zdjecie-producenta.jpg"
        (w, h), dane = przygotuj(plik, os.path.join(ROBOCZY, nazwa))
        print(f"{klucz:<20} {p['model']}: {w}×{h}, {len(dane) // 1024} KB -> {nazwa}")
        if na_sucho:
            continue
        st, r = wgraj(dane, nazwa)
        if st not in (200, 201):
            sys.exit(f"PRZERYWAM: wgranie {klucz} HTTP {st}: {str(r)[:300]}")
        opis = {"title": f"{p['model']} - zdjęcie producenta ({p['producent']})",
                "alt_text": f"{p['model']}, zdjęcie producenta ({p['producent']})",
                "caption": f"Zdjęcie producenta: {p['producent']}",
                "description": f"Zdjęcie maszyny {p['model']} ze strony producenta: {p['zrodlo']}. "
                               f"Nie jest to zdjęcie z pracowni Padir."}
        st, r = wp.call("POST", f"/wp/v2/media/{r['id']}", body=opis)
        if st != 200:
            sys.exit(f"PRZERYWAM: opis {klucz} HTTP {st}")
        d, s = r["media_details"], r["media_details"].get("sizes", {})

        def wybierz(*k):
            return next(({"url": s[x]["source_url"], "w": s[x]["width"], "h": s[x]["height"]} for x in k if x in s), None)
        media[str(r["id"])] = {"plik": r["source_url"], "w": d.get("width"), "h": d.get("height"),
                               "alt": r.get("alt_text", ""), "srednie": wybierz("medium_large", "large"),
                               "duze": wybierz("large", "1536x1536")}
        p["id"] = r["id"]
        json.dump(prod, open(PRODUCENCI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        json.dump(media, open(MEDIA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"   wgrane: media {r['id']}  {r['source_url']}  alt: {r.get('alt_text')}")
    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie wgrano)")


if __name__ == "__main__":
    main(na_sucho="--wdroz" not in sys.argv)
