#!/usr/bin/env python3
"""Publikuje landingi (albo aktualizuje już opublikowane) w wersji produkcyjnej.

    python3 landingi_publikuj.py przedmioty            # próba na sucho: hub przedmiotów i jego landingi
    python3 landingi_publikuj.py kieliszki noze        # próba na sucho, wybrane strony
    python3 landingi_publikuj.py przedmioty --wdroz    # publikacja

Hub w argumentach oznacza hub razem z jego landingami. Hub materiałów (nowa
treść strony 1212) publikuje osobny skrypt pages/materialy/materialy_publikacja.py.

Wersja produkcyjna (`<klucz>/publikacja.html`, zbuduj.do_publikacji) różni się od szkicu tylko tym, że:
  - galeria nie ma szarych pól (zostają prawdziwe zdjęcia),
  - karty „Zobacz też” i linki w zdaniach do landingów, które nie są jeszcze
    opublikowane, znikają (tekst zdania zostaje). Wrócą po ponownym uruchomieniu
    tego skryptu, kiedy tamte strony będą opublikowane.

Bezpieczniki:
  1. Najpierw odświeża narzedzia/zrodla (spis stron), potem każda strona musi przejść
     sprawdzarkę w trybie produkcyjnym (bez --szkic) z 0 błędów. Strony z tej samej
     partii traktuje jak opublikowane (--publikowane), bo hub i landingi linkują do siebie.
  2. Sprawdza rodzica i slug, i to, że pod tym adresem nie ma innej opublikowanej strony.
  3. Przed zapisem kopia do backup/publikacja-<klucz>-<id>.json (poza gitem; treść szkicu jest w gicie).
  4. Po zapisie: status, treść i adres z API, a na koniec serwowana strona z ?odswiez=
     i sprawdzarka produkcyjna bez --publikowane na świeżym spisie stron.

Pola Yoast (tytuł, opis, fraza) REST API przyjmuje tylko dla wpisów, więc skrypt je
wypisuje do wpisania w panelu.
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, WORDPRESS)
sys.path.insert(0, HERE)
from wp import call, _otwieracz  # noqa: E402
from zbuduj import wczytaj, wszystkie_klucze, adres, zbuduj_publikacje, widoczny_tekst  # noqa: E402

SPRAWDZARKA = os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py")
ODSWIEZ = os.path.join(WORDPRESS, "narzedzia", "odswiez_zrodla.py")
IDS = os.path.join(HERE, "strony-id.json")
DOMENA = "https://grawerowanie-laserowe.pl"
SZABLON = "page-no-title"
GRAWEROWANIE = 456


def odswiez_zrodla():
    w = subprocess.run([sys.executable, ODSWIEZ], capture_output=True, text=True, cwd=WORDPRESS)
    if w.returncode != 0:
        print(w.stdout[-800:], w.stderr[-800:])
        sys.exit("PRZERYWAM: odswiez_zrodla.py się nie udał")


def sprawdz(plik, publikowane=()):
    flagi = ["--publikowane=" + ",".join(publikowane)] if publikowane else []
    w = subprocess.run([sys.executable, "-I", SPRAWDZARKA, plik, "--json"] + flagi, capture_output=True, text=True)
    return json.loads(w.stdout)


def partia_z_argumentow(argumenty):
    klucze = []
    for a in argumenty:
        d = wczytaj(a)
        if d.get("strona"):
            sys.exit(f"PRZERYWAM: {a} to nowa treść strony {d['strona']}; publikuje ją pages/materialy/materialy_publikacja.py")
        klucze.append(a)
        if d.get("hub"):
            klucze += [k for k in wszystkie_klucze() if not wczytaj(k).get("hub") and wczytaj(k)["rodzic"] == d["slug"]]
    unikalne = list(dict.fromkeys(klucze))
    return [k for k in unikalne if wczytaj(k).get("hub")] + [k for k in unikalne if not wczytaj(k).get("hub")]


def oczekiwany_rodzic(d, ids):
    if d["rodzic"] == "456":
        return GRAWEROWANIE
    hub = next(h for h in wszystkie_klucze() if wczytaj(h).get("hub") and wczytaj(h)["slug"] == d["rodzic"])
    return wczytaj(hub).get("strona") or ids[hub]


def typograficznie(s):
    """WordPress (wptexturize) zamienia apostrofy i cudzysłowy na typograficzne; do porównań sprowadzamy je do prostych."""
    for z, na in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("„", '"'), ("″", '"'), ("′", "'")):
        s = s.replace(z, na)
    return s


def serwowana(sciezka):
    url = f"{DOMENA}{sciezka}?odswiez={int(time.time())}"
    try:
        with _otwieracz.open(url, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except Exception as ex:  # noqa: BLE001
        return getattr(ex, "code", None), ""


def main():
    na_sucho = "--wdroz" not in sys.argv
    argumenty = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not argumenty:
        sys.exit(__doc__)
    partia = partia_z_argumentow(argumenty)
    ids = json.load(open(IDS, encoding="utf-8"))
    brak = [k for k in partia if k not in ids]
    if brak:
        sys.exit(f"PRZERYWAM: bez szkicu w WordPressie: {brak} (najpierw landingi_wdroz.py)")

    odswiez_zrodla()
    # stan wszystkich landingów: od niego zależy, które linki zostają w wersji produkcyjnej
    wszystkie = wszystkie_klucze()
    id_strony = {k: (wczytaj(k).get("strona") or ids.get(k)) for k in wszystkie}
    st, strony = call("GET", "/wp/v2/pages?include=" + ",".join(str(i) for i in id_strony.values() if i)
                             + "&per_page=100&status=publish,draft,pending,private,future&context=edit"
                             "&_fields=id,status,link,slug,parent,title,template")
    if st != 200:
        sys.exit(f"PRZERYWAM: lista stron HTTP {st}")
    po_id = {p["id"]: p for p in strony}
    stan = {k: po_id[i]["status"] for k, i in id_strony.items() if i in po_id}
    w_partii = {adres(wczytaj(k)) for k in partia}
    opublikowane = {adres(wczytaj(k)) for k in wszystkie if stan.get(k) == "publish"} | w_partii
    jeszcze_nie = sorted(s for s in w_partii if s not in {adres(wczytaj(k)) for k in wszystkie if stan.get(k) == "publish"})

    wyniki = zbuduj_publikacje(partia, opublikowane)
    bledy = 0
    for k in partia:
        d = wczytaj(k)
        p = po_id[ids[k]]
        t, zmiany = wyniki[k]
        plik = os.path.join(HERE, k, "publikacja.html")
        w = sprawdz(plik, jeszcze_nie)
        rodzic = oczekiwany_rodzic(d, ids)
        problemy = [b["opis"] for b in w["bledy"]]
        if p["status"] not in ("draft", "publish"):
            problemy.append(f"status {p['status']}")
        if p["parent"] != rodzic:
            problemy.append(f"rodzic {p['parent']}, a powinien być {rodzic}")
        if p["slug"] != d["slug"]:
            problemy.append(f"slug {p['slug']}, a powinien być {d['slug']}")
        st, zajete = call("GET", f"/wp/v2/pages?slug={d['slug']}&parent={rodzic}&status=publish&_fields=id")
        if any(x["id"] != p["id"] for x in (zajete or [])):
            problemy.append(f"pod {adres(d)} jest już inna opublikowana strona: {[x['id'] for x in zajete]}")
        akcja = "szkic -> publikacja" if p["status"] == "draft" else "aktualizacja żywej strony"
        print(f"{k:<12} {p['id']:<5} {DOMENA}{adres(d)}")
        print(f"             {akcja}; sprawdzarka produkcyjna: {len(w['bledy'])} błędów, {len(w['ostrzezenia'])} ostrzeżeń")
        for z in zmiany:
            print(f"             - {z}")
        for x in problemy:
            print(f"             ✗ {x[:160]}")
        bledy += len(problemy)
    if bledy:
        sys.exit(f"\nPRZERYWAM: {bledy} problemów, nic nie zapisano")
    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return

    os.makedirs(os.path.join(HERE, "backup"), exist_ok=True)
    for k in partia:
        d = wczytaj(k)
        t = wyniki[k][0]
        st, p = call("GET", f"/wp/v2/pages/{ids[k]}?context=edit&_fields=id,status,title,content,slug,parent,template,link")
        json.dump({"id": p["id"], "status": p["status"], "title": p["title"]["raw"], "slug": p["slug"],
                   "parent": p["parent"], "template": p["template"], "content": p["content"]["raw"]},
                  open(os.path.join(HERE, "backup", f"publikacja-{k}-{p['id']}.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
        st, r = call("POST", f"/wp/v2/pages/{ids[k]}",
                     body={"title": d["tytul"], "content": t, "status": "publish", "template": SZABLON})
        if st != 200:
            print(json.dumps(r, ensure_ascii=False)[:500])
            sys.exit(f"PRZERYWAM: zapis {k} HTTP {st}")
        st, po = call("GET", f"/wp/v2/pages/{ids[k]}?context=edit&_fields=status,content,link,title,template")
        ok = (po["status"] == "publish" and po["content"]["raw"] == t and po["link"] == DOMENA + adres(d)
              and po["title"]["raw"] == d["tytul"] and po["template"] == SZABLON)
        print(f"zapisano {k:<12} {ids[k]}: status {po['status']}, adres {po['link']}, "
              f"treść zgodna: {po['content']['raw'] == t}, tytuł „{po['title']['raw']}”")
        if not ok:
            sys.exit(f"ALARM: {k} po zapisie różni się od zamierzonego; sprawdź ręcznie, kolejne strony wstrzymane")

    print("\nKontrola po publikacji (świeży spis stron, sprawdzarka bez --publikowane, serwowana strona):")
    odswiez_zrodla()
    zle = 0
    for k in partia:
        d = wczytaj(k)
        w = sprawdz(os.path.join(HERE, k, "publikacja.html"))
        kod, h = serwowana(adres(d))
        # nagłówek szukamy tylko w treści strony (kontener .pdw), nie w <title>
        tekst = widoczny_tekst(h.split('<div class="pdw">', 1)[1]) if '<div class="pdw">' in h else ""
        tytul = h.split("<title>", 1)[1].split("</title>", 1)[0] if "<title>" in h else "?"
        uwagi = [b["opis"][:120] for b in w["bledy"]]
        if kod != 200:
            uwagi.append(f"HTTP {kod}")
        if not tekst:
            uwagi.append("na serwowanej stronie nie ma kontenera .pdw")
        elif typograficznie(widoczny_tekst(d["hero"]["h1"])) not in typograficznie(tekst):
            uwagi.append("brak nagłówka h1 na serwowanej stronie")
        if "ramka miejsce" in h or "szkic do akceptacji" in h:
            uwagi.append("na serwowanej stronie jest ślad szkicu")
        zle += len(uwagi)
        print(f"  {k:<12} HTTP {kod}, <title> {tytul[:80]}" + ("" if uwagi else ", OK"))
        for u in uwagi:
            print(f"      ✗ {u}")
    print("\nPola Yoast do wpisania w panelu (REST ich dla stron nie przyjmuje):")
    for k in partia:
        y = wczytaj(k)["yoast"]
        print(f"  {k} ({ids[k]}): fraza „{y['focuskw']}”\n      tytuł: {y['title']}\n      opis: {y['metadesc']}")
    if zle:
        sys.exit(f"\nUWAGA: {zle} problemów po publikacji")


if __name__ == "__main__":
    main()
