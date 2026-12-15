#!/usr/bin/env python3
"""Dwie poprawki z 15.12.2026 na żywych stronach (prośba Michała: „popraw to i to”).

1. Logo w bloku kontaktowym na 456, 1019 i 1011: styl miał tylko height:66px. LiteSpeed
   potrafi dopisać do obrazka width="800" (tak rozciągnął logo na 10 landingach materiałów),
   więc dokładamy width:auto i max-width:100%, jak w landingi/zbuduj.py.
2. Aniołek „Maja” (media 2321) to lakierowana płyta MDF, nie plexi (Michał, 15.12):
   - 1019: etykieta na zdjęciu „Personalizacja / plexi” -> „Personalizacja / MDF lakierowany”,
   - 1397: karta galerii, opis materiału i alt „Plexi lustrzana + grawer” -> „Płyta MDF lakierowana + grawer”
     (kategorie karty bez zmian, więc liczniki filtrów też),
   - biblioteka mediów 2321: opis alternatywny.

    python3 logo_i_aniolek.py            # próba na sucho
    python3 logo_i_aniolek.py --wdroz

Każda strona: dokładne zamiany z oczekiwaną liczbą wystąpień, sprawdzarka produkcyjna przed i po
(zmiana nie może dołożyć błędu), kopia backup-<id>-przed-poprawkami-1512.json, zapis, GET i porównanie,
potem serwowana strona z ?odswiez=.
"""
import json
import os
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, WORDPRESS)
import wp  # noqa: E402
from wp import call  # noqa: E402

SPRAWDZARKA = os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py")
LOGO_STARE = 'alt="Padir" style="height: 66px; display: block; margin-bottom: 36px;"'
LOGO_NOWE = 'alt="Padir" style="height: 66px; width: auto; max-width: 100%; display: block; margin-bottom: 36px;"'
ANIOL_1019 = ('alt="Personalizowany anioł z imieniem Maja"',
              ">Personalizacja / plexi</span>", ">Personalizacja / MDF lakierowany</span>")
MAT_STARY, MAT_NOWY = "Plexi lustrzana + grawer", "Płyta MDF lakierowana + grawer"

# id strony -> lista (stary tekst, nowy tekst, oczekiwana liczba wystąpień)
ZMIANY = {
    456: [(LOGO_STARE, LOGO_NOWE, 1)],
    1011: [(LOGO_STARE, LOGO_NOWE, 1)],
    1019: [(LOGO_STARE, LOGO_NOWE, 1), (ANIOL_1019[1], ANIOL_1019[2], 1)],
    1397: [(f'data-title="Aniołek personalizowany „Maja”" data-mat="{MAT_STARY}"',
            f'data-title="Aniołek personalizowany „Maja”" data-mat="{MAT_NOWY}"', 1),
           (f'alt="Aniołek personalizowany „Maja” - {MAT_STARY}"', f'alt="Aniołek personalizowany „Maja” - {MAT_NOWY}"', 1),
           (f'<h3 class="pdr-h3">Aniołek personalizowany „Maja”</h3><div class="pdr-mat">{MAT_STARY}</div>',
            f'<h3 class="pdr-h3">Aniołek personalizowany „Maja”</h3><div class="pdr-mat">{MAT_NOWY}</div>', 1)],
}
# na serwowanej stronie: (ma być, nie może być)
SPRAWDZ = {
    456: ("width: auto; max-width: 100%", None),
    1011: ("width: auto; max-width: 100%", None),
    1019: ("Personalizacja / MDF lakierowany", "Personalizacja / plexi"),
    1397: (MAT_NOWY, MAT_STARY),
}
MEDIA = 2321
MEDIA_ALT = "Aniołek personalizowany „Maja” z lakierowanej płyty MDF z grawerem"


def bledy(tresc, pid):
    plik = os.path.join(HERE, f"_tmp-{pid}.html")
    open(plik, "w", encoding="utf-8").write(tresc)
    w = subprocess.run([sys.executable, "-I", SPRAWDZARKA, plik, "--json"], capture_output=True, text=True)
    os.remove(plik)
    return [b["opis"] for b in json.loads(w.stdout)["bledy"]]


def main(wdroz):
    plan = {}
    for pid, zmiany in ZMIANY.items():
        st, p = call("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=id,status,link,modified,template,content")
        if st != 200 or p["status"] != "publish":
            sys.exit(f"PRZERYWAM: strona {pid} niedostępna albo nieopublikowana ({st})")
        stara = nowa = p["content"]["raw"]
        for a, b, ile in zmiany:
            if nowa.count(a) != ile:
                sys.exit(f"PRZERYWAM: {pid}: „{a[:70]}” występuje {nowa.count(a)} razy, oczekiwano {ile}")
            nowa = nowa.replace(a, b)
        if pid == 1019 and nowa.count(ANIOL_1019[0]) != 1:
            sys.exit("PRZERYWAM: 1019: etykieta nie stoi przy zdjęciu aniołka")
        przed, po = bledy(stara, pid), bledy(nowa, pid)
        nowe = [b for b in po if b not in przed]
        print(f"{pid} {p['link']}: {len(zmiany)} zamian, sprawdzarka: przed {len(przed)}, po {len(po)}, nowych {len(nowe)}")
        for b in nowe:
            print("   ✗ NOWY:", b[:160])
        if nowe:
            sys.exit("PRZERYWAM: zmiana dokłada błędy")
        plan[pid] = (p, stara, nowa)
    st, m = call("GET", f"/wp/v2/media/{MEDIA}?context=edit&_fields=id,alt_text,title,caption,description")
    print(f"media {MEDIA}: alt „{m['alt_text']}” -> „{MEDIA_ALT}”; tytuł „{m['title']['raw']}”, "
          f"podpis „{m['caption']['raw']}”, opis „{m['description']['raw'][:80]}”")
    if not wdroz:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    for pid, (p, stara, nowa) in plan.items():
        kopia = os.path.join(HERE, f"backup-{pid}-przed-poprawkami-1512.json")
        json.dump({"id": pid, "modified": p["modified"], "template": p["template"], "content": stara},
                  open(kopia, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        st, r = call("POST", f"/wp/v2/pages/{pid}", body={"content": nowa})
        st2, po = call("GET", f"/wp/v2/pages/{pid}?context=edit&_fields=content,status,template")
        ok = st == 200 and po["content"]["raw"] == nowa and po["status"] == "publish" and po["template"] == p["template"]
        print(f"zapis {pid}: HTTP {st}, treść zgodna: {po['content']['raw'] == nowa}, status {po['status']}, kopia {os.path.basename(kopia)}")
        if not ok:
            sys.exit(f"ALARM: {pid} po zapisie różni się od zamierzonej (kopia: {os.path.basename(kopia)})")
    json.dump(m, open(os.path.join(HERE, f"backup-media-{MEDIA}-przed-poprawkami-1512.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    st, r = call("POST", f"/wp/v2/media/{MEDIA}", body={"alt_text": MEDIA_ALT})
    print(f"media {MEDIA}: HTTP {st}, alt: {r.get('alt_text')}")
    time.sleep(3)
    for pid, (p, _, _) in plan.items():
        u = f"{p['link']}?odswiez={int(time.time())}"
        with wp._otwieracz.open(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=90) as o:
            h = o.read().decode("utf-8", "replace")
        jest, nie = SPRAWDZ[pid]
        print(f"  serwowana {pid}: HTTP {o.status}, „{jest}”: {jest in h}" + (f", „{nie}”: {nie in h}" if nie else ""))


if __name__ == "__main__":
    main("--wdroz" in sys.argv)
