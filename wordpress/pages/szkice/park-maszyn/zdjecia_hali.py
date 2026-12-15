#!/usr/bin/env python3
"""Wgrywa zdjęcia maszyn z hali Padiru do biblioteki mediów (szkic „Park maszyn”, 2713).

    python3 -I zdjecia_hali.py KATALOG            # próba na sucho: kadry do podglądu, nic nie wgrywa
    python3 -I zdjecia_hali.py KATALOG --wdroz    # wgranie

KATALOG to folder ze zdjęciami od zleceniodawcy (15.12.2026, pliki 3.jpg-22.jpg, 2000 × 1333).
Oryginałów nie trzymamy w repo; tu zapisane są tylko wybór i kadry.
Uruchamiać interpreterem z Pillow (np. venv), z -I.

Co robi z każdym zdjęciem z listy ZDJECIA, którego nie ma jeszcze w hala.json:
  1. Wycina kadr (lewo, góra, prawo, dół w pikselach oryginału), zmniejsza do 1600 px
     dłuższego boku i zapisuje JPEG (jakość 85) w katalogu roboczym.
  2. Wgrywa jako padir-park-maszyn-<klucz>.jpg, z tytułem i opisem alternatywnym po polsku.
  3. Zapisuje id w hala.json, a adresy rozmiarów w media.json (dla zbuduj.py).
Niczego nie nadpisuje: klucz, który ma już id w hala.json, pomija.
"""
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, WORDPRESS)
import wp  # noqa: E402
from PIL import Image  # noqa: E402

HALA = os.path.join(HERE, "hala.json")
MEDIA = os.path.join(HERE, "media.json")
ROBOCZY = os.environ.get("PADIR_ROBOCZY", "/tmp/claude-0/-home-user-Padir/0b1fd493-c242-587c-b117-75001e9171f1/scratchpad/park/hala")
MAKS = 1600

# Maszynę rozpoznajemy po napisie na obudowie widocznym na zdjęciu (SP2000, Q500, KIMLA, 1525ATC).
# SP500: na obudowie widać tylko „…500” i „trotec”; Q500 wygląda inaczej (zdjęcia 9-13), więc to SP500,
# do potwierdzenia przez klienta (PYTANIA-DO-KLIENTA.md, Park maszyn).
ZDJECIA = [
    {"klucz": "sp2000-hero", "plik": "5.jpg", "kadr": [0, 250, 1333, 1916], "maszyna": "Trotec SP2000",
     "alt": "Laser Trotec SP2000 w hali Padiru, belka z głowicą nad stołem roboczym"},
    {"klucz": "sp2000", "plik": "6.jpg", "kadr": [100, 0, 1877, 1333], "maszyna": "Trotec SP2000",
     "alt": "Belka lasera Trotec SP2000 z głowicą tnącą nad dużym stołem w hali Padiru"},
    {"klucz": "sp500", "plik": "16.jpg", "kadr": [0, 550, 1333, 1550], "maszyna": "Trotec SP500",
     "alt": "Laser Trotec SP500 w hali Padiru, przeszklona pokrywa nad stołem roboczym"},
    {"klucz": "q500", "plik": "12.jpg", "kadr": [100, 0, 1877, 1333], "maszyna": "Trotec Q500",
     "alt": "Laser Trotec Q500 w hali Padiru z otwartą pokrywą"},
    {"klucz": "q500-glowica", "plik": "15.jpg", "kadr": [0, 0, 1777, 1333], "maszyna": "Trotec Q500",
     "alt": "Głowica lasera Trotec Q500 nad stołem roboczym"},
    {"klucz": "kimla", "plik": "17.jpg", "kadr": [223, 0, 2000, 1333], "maszyna": "Kimla BPF 2131",
     "alt": "Frezarka CNC Kimla w hali Padiru, głowica nad płytą z wyfrezowanymi otworami"},
    {"klucz": "kimla-narzedzia", "plik": "21.jpg", "kadr": [150, 0, 1927, 1333], "maszyna": "Kimla BPF 2131",
     "alt": "Głowica frezarki Kimla nad płytą, w tle stojak z oprawkami narzędzi"},
    {"klucz": "pgcnc", "plik": "22.jpg", "kadr": [223, 0, 2000, 1333], "maszyna": "PG CNC 1525 ATC",
     "alt": "Głowica frezarki PG CNC 1525 ATC w hali Padiru"},
]


def przygotuj(plik, kadr, cel):
    im = Image.open(plik)
    im.load()
    im = im.convert("RGB").crop(tuple(kadr))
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


def main(katalog, na_sucho=True):
    hala = json.load(open(HALA, encoding="utf-8")) if os.path.exists(HALA) else {}
    media = json.load(open(MEDIA, encoding="utf-8")) if os.path.exists(MEDIA) else {}
    os.makedirs(ROBOCZY, exist_ok=True)
    for z in ZDJECIA:
        k = z["klucz"]
        if hala.get(k, {}).get("id"):
            print(f"{k:<16} już wgrane: {hala[k]['id']}")
            continue
        plik = os.path.join(katalog, z["plik"])
        if not os.path.exists(plik):
            sys.exit(f"PRZERYWAM: nie ma pliku {plik}")
        nazwa = f"padir-park-maszyn-{k}.jpg"
        (w, h), dane = przygotuj(plik, z["kadr"], os.path.join(ROBOCZY, nazwa))
        print(f"{k:<16} {z['plik']:>6} -> {nazwa}: {w}×{h}, {len(dane) // 1024} KB")
        if na_sucho:
            continue
        st, r = wgraj(dane, nazwa)
        if st not in (200, 201):
            sys.exit(f"PRZERYWAM: wgranie {k} HTTP {st}: {str(r)[:300]}")
        opis = {"title": f"{z['maszyna']} w hali Padiru",
                "alt_text": z["alt"],
                "description": f"Zdjęcie z hali Padiru (ul. Matuszewska 14, Warszawa), przesłane 15.12.2026. "
                               f"Maszyna: {z['maszyna']}."}
        st, r = wp.call("POST", f"/wp/v2/media/{r['id']}", body=opis)
        if st != 200:
            sys.exit(f"PRZERYWAM: opis {k} HTTP {st}")
        d, s = r["media_details"], r["media_details"].get("sizes", {})

        def wybierz(*klucze):
            return next(({"url": s[x]["source_url"], "w": s[x]["width"], "h": s[x]["height"]}
                         for x in klucze if x in s), None)
        media[str(r["id"])] = {"plik": r["source_url"], "w": d.get("width"), "h": d.get("height"),
                               "alt": r.get("alt_text", ""), "srednie": wybierz("medium_large", "large"),
                               "duze": wybierz("large", "1536x1536")}
        hala[k] = {"id": r["id"], "plik": z["plik"], "maszyna": z["maszyna"], "alt": r.get("alt_text", "")}
        json.dump(hala, open(HALA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        json.dump(media, open(MEDIA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"   wgrane: media {r['id']}  {r['source_url']}")
    if na_sucho:
        print(f"\n(PRÓBA NA SUCHO, nic nie wgrano; kadry w {ROBOCZY})")


if __name__ == "__main__":
    argumenty = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(argumenty) != 1:
        sys.exit(__doc__)
    main(argumenty[0], na_sucho="--wdroz" not in sys.argv)
