#!/usr/bin/env python3
"""Zapisuje landingi produktów i materiałów do WordPressa jako SZKICE.

    python3 landingi_wdroz.py                    # próba na sucho, wszystkie strony
    python3 landingi_wdroz.py kieliszki noze     # próba na sucho, wybrane
    python3 landingi_wdroz.py --wdroz            # zapis szkiców

Kolejność: najpierw huby, potem landingi. Rodzic landingu:
  - przedmioty: hub /grawerowanie-laserowe/przedmioty/ (szkic 2652, rodzic 456),
  - materiały: opublikowana strona 1212 /materialy-do-grawerowania/.
Hub materiałów to nowa treść strony 1212. Do akceptacji leży jako osobny szkic
(slug `szkic_slug`, bez rodzica, id w strony-id.json); na 1212 trafia dopiero
skryptem pages/materialy/materialy_publikacja.py. Identyfikatory zapisanych stron
są w strony-id.json, żeby kolejne uruchomienie nadpisało te same szkice.

Bezpieczniki:
  1. Treść każdej strony musi przejść `sprawdz_szkic.py --szkic` z 0 błędów.
  2. Skrypt zmienia tylko strony w stanie draft. Opublikowaną stronę pomija
     (publikację i zmiany na żywych landingach robi landingi_publikuj.py).
  3. Przed nadpisaniem szkicu zapisuje kopię w backup/<klucz>-<id>.json.
  4. Po zapisie sprawdza status, rodzica i zgodność treści z plikiem.

Tytuł szkicu ma dopisek „(szkic do akceptacji)”. Przy publikacji trzeba go
usunąć (tytuł SEO z Yoasta go nie ma).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, WORDPRESS)
sys.path.insert(0, HERE)
from wp import call  # noqa: E402
from zbuduj import wczytaj, wszystkie_klucze, adres  # noqa: E402

SPRAWDZARKA = os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py")
IDS = os.path.join(HERE, "strony-id.json")
SZABLON = "page-no-title"
DOPISEK = " (szkic do akceptacji)"
GRAWEROWANIE = 456


def main():
    na_sucho = "--wdroz" not in sys.argv
    wybrane = [a for a in sys.argv[1:] if not a.startswith("--")] or wszystkie_klucze()
    huby = [k for k in wybrane if wczytaj(k).get("hub")]
    klucze = huby + [k for k in wybrane if k not in huby]
    ids = json.load(open(IDS, encoding="utf-8")) if os.path.exists(IDS) else {}

    for k in klucze:
        d = wczytaj(k)
        plik = os.path.join(HERE, k, "strona.html")
        tresc = open(plik, encoding="utf-8").read()
        w = subprocess.run([sys.executable, "-I", SPRAWDZARKA, plik, "--szkic"], capture_output=True, text=True)
        if w.returncode != 0:
            print(w.stdout)
            sys.exit(f"PRZERYWAM: {k} nie przechodzi sprawdzarki")
        slug = d.get("szkic_slug") or d["slug"]
        if d.get("strona"):
            rodzic = 0          # szkic nowej treści istniejącej strony, bez miejsca w drzewie
        elif d["rodzic"] == "456":
            rodzic = GRAWEROWANIE
        else:
            hub = next(h for h in wszystkie_klucze() if wczytaj(h).get("hub") and wczytaj(h)["slug"] == d["rodzic"])
            # hub, który jest nową treścią opublikowanej strony (1212), jest rodzicem od razu
            rodzic = wczytaj(hub).get("strona") or ids.get(hub)
            if not rodzic and not na_sucho:
                sys.exit(f"PRZERYWAM: hub {hub} nie ma jeszcze id; zapisz najpierw hub")

        p = None
        if ids.get(k):
            st, p = call("GET", f"/wp/v2/pages/{ids[k]}?context=edit&_fields=id,status,parent,content,link")
            if st != 200:
                p = None
        if p is None and rodzic is not None:
            st, lista = call("GET", f"/wp/v2/pages?slug={slug}&parent={rodzic}"
                                    f"&status=draft,pending,private,publish,future&context=edit"
                                    f"&_fields=id,status,parent,content,link")
            p = lista[0] if st == 200 and lista else None
        if p and p["status"] == "publish":
            print(f"{k:<12} {adres(d):<70} opublikowana ({p['id']}), pomijam; zmiany na żywej stronie: landingi_publikuj.py")
            continue
        if p and p["status"] == "trash" and d.get("strona"):
            print(f"{k:<12} {adres(d):<70} treść jest już na stronie {d['strona']} (szkic {p['id']} w koszu), pomijam; "
                  f"zmiany: pages/materialy/materialy_publikacja.py")
            continue
        if p and p["status"] != "draft":
            sys.exit(f"PRZERYWAM: strona {p['id']} ({k}) ma status {p['status']}; ten skrypt zmienia tylko szkice")

        if p and d.get("strona") and p["id"] == d["strona"]:
            sys.exit(f"PRZERYWAM: {k} wskazuje na opublikowaną stronę {d['strona']}; szkic musi być osobną stroną")
        opis = f"{'szkic ' + str(p['id']) if p else 'nowy szkic'}, rodzic {rodzic if rodzic is not None else '(hub jeszcze nie zapisany)'}"
        if d.get("strona"):
            opis += f", nowa treść strony {d['strona']}"
        print(f"{k:<12} {adres(d):<70} {opis}")
        if na_sucho:
            continue

        if p:
            os.makedirs(os.path.join(HERE, "backup"), exist_ok=True)
            kopia = os.path.join(HERE, "backup", f"{k}-{p['id']}.json")
            json.dump({"id": p["id"], "content": p["content"]["raw"]}, open(kopia, "w", encoding="utf-8"),
                      ensure_ascii=False, indent=1)
        cialo = {"title": d["tytul"] + DOPISEK, "slug": slug, "status": "draft", "parent": rodzic,
                 "content": tresc, "template": SZABLON, "comment_status": "closed",
                 "meta": {f"_yoast_wpseo_{a}": b for a, b in d["yoast"].items()}}
        st, r = call("POST", f"/wp/v2/pages/{p['id']}" if p else "/wp/v2/pages", body=cialo)
        if st not in (200, 201):
            print(json.dumps(r, ensure_ascii=False)[:500])
            sys.exit(f"PRZERYWAM: zapis {k} HTTP {st}")
        if r.get("status") != "draft":
            call("POST", f"/wp/v2/pages/{r['id']}", body={"status": "draft"})
            sys.exit(f"ALARM: strona {r['id']} miała status {r.get('status')}, cofnięta do szkicu")
        ids[k] = r["id"]
        json.dump(ids, open(IDS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        st, po = call("GET", f"/wp/v2/pages/{r['id']}?context=edit&_fields=id,status,parent,content,meta,template")
        yoast = {a: b for a, b in po.get("meta", {}).items() if "yoast" in a and b}
        zgodna = po["content"]["raw"] == tresc
        print(f"             zapisano {r['id']}: status {po['status']}, rodzic {po['parent']}, szablon {po['template']}, "
              f"treść zgodna: {zgodna}, pola Yoast: {len(yoast)}/3")
        if not zgodna or po["parent"] != rodzic:
            sys.exit("UWAGA: treść albo rodzic w WordPressie różni się od zamierzonych")

    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
    else:
        print("\nPodgląd po zalogowaniu: https://grawerowanie-laserowe.pl/?page_id=<id>&preview=true")
        for k in klucze:
            print(f"  {k:<12} https://grawerowanie-laserowe.pl/?page_id={ids[k]}&preview=true")


if __name__ == "__main__":
    main()
