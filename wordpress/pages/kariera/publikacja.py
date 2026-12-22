#!/usr/bin/env python3
"""Zapisuje w WordPressie stronę „Kariera” (/kariera/) i strony ofert (/kariera/<slug>/).

    python3 publikacja.py                  # próba na sucho
    python3 publikacja.py --szkic-ofert    # nowe oferty jako szkice (do podglądu), /kariera/ bez zmian
    python3 publikacja.py --wdroz          # oferty, potem lista: zapis i publikacja

Przed zapisem: zbuduj.py musi dać to samo, co leży w plikach, sprawdz_szkic.py --bez-formularza
ma mieć 0 błędów, a z każdej istniejącej strony powstaje kopia backup-<id>-<data>.json.
Po zapisie: GET i porównanie z plikiem, a po publikacji kontrola serwowanych stron tak,
jak widzi je odwiedzający. Skrypt przypomina też o opublikowanych ofertach, których
nie ma już w tresc.json.
"""
import importlib.util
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

# landingi też mają zbuduj.py (importuje je nasz), więc nasz ładujemy pod inną nazwą
_spec = importlib.util.spec_from_file_location("zbuduj_kariera", os.path.join(HERE, "zbuduj.py"))
zbuduj = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(zbuduj)

ADRES = "https://grawerowanie-laserowe.pl"


def znajdz(slug, rodzic):
    st, r = call("GET", f"/wp/v2/pages?slug={slug}&status=draft,pending,private,publish,future&context=edit"
                        "&_fields=id,slug,status,parent,title,content")
    if st != 200:
        sys.exit(f"nie sprawdziłem, czy strona {slug} istnieje: HTTP {st}")
    return next((x for x in r if x["parent"] == rodzic), None)


def sprawdz_plik(plik, publikowane):
    w = subprocess.run([sys.executable, "-I", os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py"),
                        os.path.join(HERE, plik), "--bez-formularza", f"--publikowane={publikowane}"],
                       capture_output=True, text=True)
    print(w.stdout.strip())
    if w.returncode:
        sys.exit("PRZERYWAM: sprawdzarka zgłasza błędy.")


def zapisz(p, tytul, slug, rodzic, tresc, status):
    if p:
        kopia = os.path.join(HERE, time.strftime(f"backup-{p['id']}-%Y%m%d-%H%M%S.json"))
        json.dump({"id": p["id"], "status": p["status"], "title": p["title"]["raw"], "content": p["content"]["raw"]},
                  open(kopia, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"kopia: {os.path.basename(kopia)}")
    cialo = {"title": tytul, "slug": slug, "status": status, "parent": rodzic, "template": "page-no-title",
             "content": tresc, "comment_status": "closed", "ping_status": "closed"}
    st, r = call("POST", f"/wp/v2/pages/{p['id']}" if p else "/wp/v2/pages", body=cialo)
    if st not in (200, 201):
        sys.exit(f"zapis nieudany: HTTP {st} {json.dumps(r, ensure_ascii=False)[:400]}")
    st, po = call("GET", f"/wp/v2/pages/{r['id']}?context=edit&_fields=id,slug,status,parent,link,title,template,content")
    zgodne = {"status": po["status"] == status, "slug": po["slug"] == slug, "tytuł": po["title"]["raw"] == tytul,
              "rodzic": po["parent"] == rodzic, "szablon": po["template"] == "page-no-title",
              "treść": po["content"]["raw"].strip() == tresc.strip()}
    print(f"zapis: id {po['id']}, {po['status']}, {po['link']}\n  zgodność z plikiem: {zgodne}")
    if not all(zgodne.values()):
        sys.exit("UWAGA: zapisana strona różni się od pliku")
    return po


def sprawdz_serwowana(adres, fragmenty):
    """Pobiera stronę bez parametru, jak odwiedzający. LiteSpeed może jeszcze trzymać starą wersję albo 404."""
    for p in range(4):
        time.sleep(3)
        try:
            with wp._otwieracz.open(urllib.request.Request(adres, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as o:
                h, kod, cache = o.read().decode("utf-8", "replace"), o.status, o.headers.get("x-litespeed-cache", "-")
        except urllib.error.HTTPError as e:
            h, kod, cache = "", e.code, e.headers.get("x-litespeed-cache", "-")
        tekst = h.replace("\u00a0", " ").replace("&nbsp;", " ")  # nb() wstawia twarde spacje
        srodek = h.split('class="pdw"', 1)[-1].split("</main>")[0]
        wynik = {f: f in tekst for f in fragmenty}
        wynik |= {"bez noindex": "noindex" not in h.split("</head>")[0], "bez półpauz": "–" not in srodek}
        print(f"serwowana {adres}: HTTP {kod}, cache={cache}\n  {wynik}")
        if kod == 200 and all(wynik.values()):
            return
    sys.exit("UWAGA: serwowana strona nie ma wszystkiego, co powinna")


def main():
    d = json.load(open(os.path.join(HERE, "tresc.json"), encoding="utf-8"))
    strony = zbuduj.strony(d)
    for plik, t in strony.items():
        if open(os.path.join(HERE, plik), encoding="utf-8").read() != t:
            sys.exit(f"PRZERYWAM: {plik} nie zgadza się z tresc.json, uruchom zbuduj.py")
    oferty = [(o, f'oferty/{o["slug"]}.html') for o in d["ogloszenia"]]
    publikowane = ",".join(zbuduj.adres(d, o) for o, _ in oferty)
    for plik in strony:
        sprawdz_plik(plik, publikowane)

    lista = znajdz(d["slug"], 0)
    if not lista:
        sys.exit("nie znalazłem strony Kariera (id 2778)")
    print(f"\nlista: {lista['id']} [{lista['status']}]")
    istniejace = {o["slug"]: znajdz(o["slug"], lista["id"]) for o, _ in oferty}
    for slug, p in istniejace.items():
        print(f"oferta {slug}: " + (f"{p['id']} [{p['status']}]" if p else "nowa"))
    st, dzieci = call("GET", f"/wp/v2/pages?parent={lista['id']}&status=publish&per_page=100&_fields=id,slug")
    for x in dzieci:
        if x["slug"] not in istniejace:
            print(f"UWAGA: oferta {x['id']} /{x['slug']}/ jest opublikowana, a nie ma jej w tresc.json: przenieś ją do szkiców")

    szkic, wdroz = "--szkic-ofert" in sys.argv, "--wdroz" in sys.argv
    if not szkic and not wdroz:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    ids = {"lista": {"id": lista["id"], "slug": d["slug"]}, "oferty": {}}
    for o, plik in oferty:
        p = istniejace[o["slug"]]
        if szkic and p and p["status"] == "publish":
            print(f"oferta {p['id']} jest opublikowana, --szkic-ofert jej nie rusza")
            ids["oferty"][o["slug"]] = p["id"]
            continue
        po = zapisz(p, o["stanowisko"], o["slug"], lista["id"], strony[plik], "publish" if wdroz else "draft")
        ids["oferty"][o["slug"]] = po["id"]
    json.dump(ids, open(os.path.join(HERE, "strona-id.json"), "w"), indent=1)
    if not wdroz:
        return
    # lista na końcu, żeby karta nigdy nie prowadziła do nieopublikowanej oferty
    zapisz(lista, d["tytul"], d["slug"], 0, strony["strona.html"], "publish")
    for o, _ in oferty:
        sprawdz_serwowana(ADRES + zbuduj.adres(d, o), [o["stanowisko"], d["telefon"], o["temat_maila"], d["aplikuj"]["h2"]])
    sprawdz_serwowana(f'{ADRES}/{d["slug"]}/', [d["hero"]["h1"]] + [f'href="{zbuduj.adres(d, o)}"' for o, _ in oferty]
                      + [o["stanowisko"] for o, _ in oferty])


if __name__ == "__main__":
    main()
