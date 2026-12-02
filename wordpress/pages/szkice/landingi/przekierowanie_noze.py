#!/usr/bin/env python3
"""Stara strona noży (2228) -> nowy landing noży: przekierowanie 301 i wycofanie starej strony.

Uruchamiać dopiero po publikacji landingu /grawerowanie-laserowe/przedmioty/grawerowane-noze/.

    python3 przekierowanie_noze.py            # próba na sucho
    python3 przekierowanie_noze.py --wdroz

Co robi:
  1. Sprawdza, że landing noży jest opublikowany pod nowym adresem i serwowany (HTTP 200).
  2. Dodaje w wtyczce Przekierowanie (Redirection, grupa 1 „Przekierowania”) regułę 301
     ze starego adresu na nowy, z tymi samymi flagami co wcześniejsze reguły serwisu
     (flag_query „pass”: adres z parametrami, np. ?gclid=, też przekierowuje),
     chyba że reguła dla starego adresu już istnieje.
  3. Na żywej stronie 8 (/produkty/) podmienia jedyny link do starej strony na nowy landing
     (karta „Zobacz noże”), z kopią backup-8-przed-linkiem-noze.json.
  4. Robi kopię strony 2228 i przełącza ją na szkic (treść zostaje w WordPressie).
  5. Sprawdza po zapisie: status 2228, link na 8 i serwowane przekierowanie (także z parametrem).
"""
import json
import os
import ssl
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, WORDPRESS)
from wp import call  # noqa: E402

STARA_ID = 2228
PRODUKTY = 8
DOMENA = "https://grawerowanie-laserowe.pl"
STARY = "/grawerowanie-laserowe/grawerowanie-na-nozu/"
NOWY = "/grawerowanie-laserowe/przedmioty/grawerowane-noze/"
GRUPA = 1
FLAGI = {"source": {"flag_query": "pass", "flag_case": True, "flag_trailing": True, "flag_regex": False}}
KOPIA = os.path.join(HERE, "backup-2228-przed-przekierowaniem.json")
KOPIA_8 = os.path.join(HERE, "backup-8-przed-linkiem-noze.json")


class _BezPrzekierowan(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def _otwieracz(przekierowania=True):
    proxy = os.environ.get("HTTPS_PROXY")
    ca = "/root/.ccr/ca-bundle.crt"
    h = [urllib.request.ProxyHandler({"https": proxy} if proxy else {})]
    if os.path.exists(ca):
        h.append(urllib.request.HTTPSHandler(context=ssl.create_default_context(cafile=ca)))
    if not przekierowania:
        h.append(_BezPrzekierowan())
    return urllib.request.build_opener(*h)


def serwowany(sciezka, przekierowania=True):
    """(kod HTTP, nagłówek Location) dla publicznego adresu."""
    try:
        with _otwieracz(przekierowania).open(DOMENA + sciezka, timeout=60) as r:
            return r.status, r.headers.get("Location")
    except urllib.error.HTTPError as ex:
        return ex.code, ex.headers.get("Location")


def main(na_sucho=True):
    ids = json.load(open(os.path.join(HERE, "strony-id.json"), encoding="utf-8"))
    st, nowa = call("GET", f"/wp/v2/pages/{ids['noze']}?context=edit&_fields=id,status,link")
    kod, _ = serwowany(f"{NOWY}?odswiez={int(time.time())}")
    print(f"landing noży {nowa['id']}: {nowa['status']}  {nowa['link']}  (serwowany: HTTP {kod})")
    if nowa["status"] != "publish" or nowa["link"] != DOMENA + NOWY or kod != 200:
        msg = "landing noży nie jest jeszcze opublikowany i serwowany pod nowym adresem"
        if not na_sucho:
            sys.exit("PRZERYWAM: " + msg)
        print("  (" + msg + "; przy --wdroz skrypt się zatrzyma)")

    st, ist = call("GET", "/redirection/v1/redirect?filterBy%5Burl%5D=grawerowanie-na-nozu")
    istnieje = [x for x in ist.get("items", []) if x["url"].rstrip("/") == STARY.rstrip("/")]
    print(f"reguła 301 {STARY} -> {NOWY}: {'już jest (id ' + str(istnieje[0]['id']) + ')' if istnieje else 'do dodania'}")

    st, p8 = call("GET", f"/wp/v2/pages/{PRODUKTY}?context=edit&_fields=id,status,content")
    c8 = p8["content"]["raw"]
    stary_href, nowy_href = f'href="{STARY}"', f'href="{NOWY}"'
    print(f"strona {PRODUKTY} (/produkty/): linków do starej strony noży {c8.count(stary_href)} -> 0")
    if c8.count(stary_href) > 1:
        sys.exit("PRZERYWAM: na stronie 8 jest więcej niż jeden link do starej strony noży; sprawdź ręcznie")

    st, stara = call("GET", f"/wp/v2/pages/{STARA_ID}?context=edit&_fields=id,status,link,content,title")
    print(f"stara strona {STARA_ID}: {stara['status']}  {stara['link']}  -> szkic")
    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return

    if not istnieje:
        st, r = call("POST", "/redirection/v1/redirect", body={
            "url": STARY, "match_type": "url", "match_data": FLAGI, "action_type": "url", "action_code": 301,
            "action_data": {"url": NOWY}, "group_id": GRUPA, "regex": False})
        print(f"dodanie reguły: HTTP {st}")
        if st not in (200, 201):
            print(json.dumps(r, ensure_ascii=False)[:300])
            sys.exit(1)

    if stary_href in c8:
        json.dump({"id": PRODUKTY, "status": p8["status"], "content": c8},
                  open(KOPIA_8, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        nowa8 = c8.replace(stary_href, nowy_href)
        st, r = call("POST", f"/wp/v2/pages/{PRODUKTY}", body={"content": nowa8})
        st, po8 = call("GET", f"/wp/v2/pages/{PRODUKTY}?context=edit&_fields=content,status")
        print(f"strona 8: HTTP {st}, status {po8['status']}, treść zgodna: {po8['content']['raw'] == nowa8}")
        if po8["content"]["raw"] != nowa8:
            sys.exit("ALARM: treść strony 8 po zapisie różni się od zamierzonej (kopia: " + os.path.basename(KOPIA_8) + ")")

    json.dump({"id": STARA_ID, "status": stara["status"], "title": stara["title"]["raw"],
               "content": stara["content"]["raw"]}, open(KOPIA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    st, r = call("POST", f"/wp/v2/pages/{STARA_ID}", body={"status": "draft"})
    st2, po = call("GET", f"/wp/v2/pages/{STARA_ID}?context=edit&_fields=status")
    print(f"stara strona na szkic: HTTP {st}, status po zapisie {po.get('status')}")
    if po.get("status") != "draft":
        sys.exit("ALARM: strona 2228 nie przeszła w szkic")

    zle = 0
    for sufiks in ("", f"?odswiez={int(time.time())}", "?gclid=test"):
        kod, gdzie = serwowany(STARY + sufiks, przekierowania=False)
        # flag_query „pass” przenosi parametry na nowy adres, więc porównujemy samą ścieżkę
        ok = kod == 301 and (gdzie or "").split("?")[0].rstrip("/").endswith(NOWY.rstrip("/"))
        zle += not ok
        print(f"  {STARY}{sufiks}: HTTP {kod} -> {gdzie}  {'OK' if ok else '✗'}")
    if zle:
        sys.exit("UWAGA: przekierowanie nie działa tak, jak powinno")


if __name__ == "__main__":
    main(na_sucho="--wdroz" not in sys.argv)
