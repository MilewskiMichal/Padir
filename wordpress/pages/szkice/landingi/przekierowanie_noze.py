#!/usr/bin/env python3
"""Stara strona noży (2228) -> nowy landing noży: przekierowanie 301 i wycofanie starej strony.

Uruchamiać dopiero po publikacji landingu /grawerowanie-laserowe/przedmioty/grawerowane-noze/.

    python3 przekierowanie_noze.py            # próba na sucho
    python3 przekierowanie_noze.py --wdroz

Co robi:
  1. Sprawdza, że landing noży jest opublikowany i odpowiada pod nowym adresem.
  2. Dodaje w wtyczce Przekierowanie (Redirection, grupa 1 „Przekierowania”, jak
     wcześniejsze przekierowania w serwisie) regułę 301 ze starego adresu na nowy,
     chyba że reguła dla starego adresu już istnieje.
  3. Robi kopię strony 2228 i przełącza ją na szkic (treść zostaje w WordPressie).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, WORDPRESS)
from wp import call  # noqa: E402

STARA_ID = 2228
STARY = "/grawerowanie-laserowe/grawerowanie-na-nozu/"
NOWY = "/grawerowanie-laserowe/przedmioty/grawerowane-noze/"
GRUPA = 1
KOPIA = os.path.join(HERE, "backup-2228-przed-przekierowaniem.json")


def main(na_sucho=True):
    ids = json.load(open(os.path.join(HERE, "strony-id.json"), encoding="utf-8"))
    st, nowa = call("GET", f"/wp/v2/pages/{ids['noze']}?context=edit&_fields=id,status,link")
    print(f"landing noży {nowa['id']}: {nowa['status']}  {nowa['link']}")
    if nowa["status"] != "publish" or not nowa["link"].endswith(NOWY):
        msg = "landing noży nie jest jeszcze opublikowany pod nowym adresem"
        if not na_sucho:
            sys.exit("PRZERYWAM: " + msg)
        print("  (" + msg + "; przy --wdroz skrypt się zatrzyma)")
    st, ist = call("GET", "/redirection/v1/redirect?filterBy%5Burl%5D=grawerowanie-na-nozu")
    istnieje = [x for x in ist.get("items", []) if x["url"].rstrip("/") == STARY.rstrip("/")]
    print(f"reguła 301 {STARY} -> {NOWY}: {'już jest (id ' + str(istnieje[0]['id']) + ')' if istnieje else 'do dodania'}")
    st, stara = call("GET", f"/wp/v2/pages/{STARA_ID}?context=edit&_fields=id,status,link,content,title")
    print(f"stara strona {STARA_ID}: {stara['status']}  {stara['link']}  -> szkic")
    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    if not istnieje:
        st, r = call("POST", "/redirection/v1/redirect", body={
            "url": STARY, "match_type": "url", "action_type": "url", "action_code": 301,
            "action_data": {"url": NOWY}, "group_id": GRUPA, "regex": False})
        print(f"dodanie reguły: HTTP {st}")
        if st not in (200, 201):
            print(json.dumps(r, ensure_ascii=False)[:300])
            sys.exit(1)
    json.dump({"id": STARA_ID, "status": stara["status"], "title": stara["title"]["raw"],
               "content": stara["content"]["raw"]}, open(KOPIA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    st, r = call("POST", f"/wp/v2/pages/{STARA_ID}", body={"status": "draft"})
    print(f"stara strona na szkic: HTTP {st}, status {r.get('status')}")
    print(f"sprawdź: https://grawerowanie-laserowe.pl{STARY}?odswiez=1 powinno przekierować na {NOWY}")


if __name__ == "__main__":
    main(na_sucho="--wdroz" not in sys.argv)
