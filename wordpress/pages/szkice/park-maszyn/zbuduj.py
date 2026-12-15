#!/usr/bin/env python3
"""Składa szkic strony „Park maszyn” (/park-maszyn/) w układzie .pdw.

    python3 zbuduj.py                  # tresc.json -> strona.html
    python3 zbuduj.py --podobienstwo   # do tego: ciągi 7 słów wspólne z opublikowanymi stronami
                                       # (PADIR_KORPUS) i z landingami

Wygląd i części wspólne (zdjęcia, FAQ, formularz, arkusze .pdw, powiększanie zdjęć)
bierzemy z ../landingi/zbuduj.py, żeby strona wyglądała jak 456 i landingi.

Zdjęcia:
  - "producent": klucz z producenci.json, czyli zdjęcie maszyny od producenta wgrane do
    biblioteki mediów (media_wgraj.py). Pod zdjęciem zawsze stoi podpis „zdjęcie producenta”,
    żeby nie udawało zdjęcia z pracowni.
  - "u_nas": zdjęcie z naszej hali ({"id": ...}), lista takich zdjęć albo szare pole
    ({"miejsce": ...}) do czasu, aż Padir dośle zdjęcie. Szare pola przechodzą sprawdzarkę tylko
    z --szkic. Zdjęcia z hali z 15.12.2026 wgrywa zdjecia_hali.py (id w hala.json).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LANDINGI = os.path.join(os.path.dirname(HERE), "landingi")
sys.path.insert(0, LANDINGI)
import zbuduj as zb  # noqa: E402
from zbuduj import (GRANAT, TEKST, SZARY, JASNE, KONT, NADTYTUL, H2, WSTEP, H3, KARTA_P, SIATKA,  # noqa: E402
                    naglowek_sekcji, obraz, sekcja_faq, sekcja_kontakt, nb, e, widoczny_tekst)

PRODUCENCI = os.path.join(HERE, "producenci.json")
TRESC = os.path.join(HERE, "tresc.json")
MEDIA = os.path.join(HERE, "media.json")


def przygotuj_media():
    """Zdjęcia z landingów + zdjęcia tej strony (media.json obok)."""
    wspolne = zb.media()
    if os.path.exists(MEDIA):
        wspolne.update(json.load(open(MEDIA, encoding="utf-8")))


def producenci():
    return json.load(open(PRODUCENCI, encoding="utf-8")) if os.path.exists(PRODUCENCI) else {}


def kafel(z, podpis, tlo="#EEF1F7", dopasuj="cover", zoom=True):
    return (f'<figure style="margin:0;display:flex;flex-direction:column;min-width:0">'
            f'<div style="position:relative;aspect-ratio:4 / 3;overflow:hidden;border-radius:22px 6px 22px 22px;background:{tlo}">'
            f'{obraz(z, dopasuj=dopasuj, zoom=zoom)}</div>'
            f'<figcaption style="padding:10px 4px 0;font:400 12.5px/1.45 Poppins,sans-serif;color:{SZARY}">{podpis}</figcaption></figure>')


def zdjecia_maszyny(m):
    # najpierw zdjęcia z naszej hali (jedno albo lista), potem zdjęcie producenta
    u_nas = m["u_nas"] if isinstance(m["u_nas"], list) else [m["u_nas"]]
    kafle = [kafel(z, z["podpis"]) for z in u_nas]
    prod = producenci().get(m.get("producent") or "")
    if m.get("producent"):
        if prod and prod.get("id"):
            z = {"id": prod["id"], "alt": f'{m["model"]}, zdjęcie producenta ({prod["producent"]})'}
            kafle.append(kafel(z, f'{m["model"]}, zdjęcie producenta ({prod["producent"]}).', tlo="#FFFFFF",
                               dopasuj="contain"))
        else:
            # bez zgody producenta zdjęcia nie wgrywamy (media_wgraj.py), w szkicu stoi szare pole
            kto = prod["producent"] if prod else "producenta"
            kafle.append(kafel({"miejsce": f'{m["model"]} od producenta (czeka na zgodę: {kto})'},
                               f'{m["model"]}, zdjęcie producenta.'))
    # przy nieparzystej liczbie kafli pierwsze zdjęcie zajmuje cały rząd, żeby żaden kafel nie wisiał sam
    if len(kafle) > 1 and len(kafle) % 2:
        kafle[0] = kafle[0].replace('<figure style="', '<figure style="grid-column:1/-1;', 1)
    # dwa kafle obok siebie, a na wąskim ekranie jeden pod drugim, żeby zdjęcia nie były za małe
    return (f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:14px;'
            f'align-content:start">{"".join(kafle)}</div>')


def blok_maszyny(m, odwroc=False):
    parametry = "".join(
        f'<div style="display:flex;justify-content:space-between;gap:16px;border-top:1px solid #E1E2E8;padding:9px 0">'
        f'<span style="font:300 13.5px/1.4 Poppins,sans-serif;color:{SZARY}">{a}</span>'
        f'<span style="font:600 13.5px/1.4 Poppins,sans-serif;color:{TEKST};text-align:right">{b}</span></div>'
        for a, b in m["parametry"])
    korzysci = "".join(
        f'<li style="position:relative;padding-left:20px;margin:0 0 10px;font:300 15px/1.65 Poppins,sans-serif;color:#4A4A50">'
        f'<span aria-hidden="true" style="position:absolute;left:0;top:.62em;width:8px;height:8px;border-radius:2px;'
        f'background:{GRANAT}"></span>{k}</li>' for k in m["korzysci"])
    tekst = (f'<div style="min-width:0">'
             f'<span style="display:inline-block;font:600 11px/1 Poppins,sans-serif;letter-spacing:.1em;text-transform:uppercase;'
             f'color:{GRANAT};background:#E8EDF7;padding:7px 12px;border-radius:12px 3px 12px 12px;margin:0 0 14px">{m["znacznik"]}</span>'
             f'<h3 style="font:800 clamp(22px,2.6vw,28px)/1.15 Poppins,sans-serif;margin:0 0 8px;color:{TEKST}!important">{m["model"]}</h3>'
             f'<p style="font:300 16px/1.65 Poppins,sans-serif;color:#4A4A50;margin:0 0 18px">{m["opis"]}</p>'
             f'<div style="margin:0 0 22px;border-bottom:1px solid #E1E2E8">{parametry}</div>'
             f'<div style="background:#fff;border-radius:24px 6px 24px 24px;padding:20px 22px 12px">'
             f'<div style="font:700 13px/1 Poppins,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:{GRANAT};'
             f'margin:0 0 14px">Co to daje Tobie</div><ul style="list-style:none;margin:0;padding:0">{korzysci}</ul></div></div>')
    zdjecia = zdjecia_maszyny(m)
    czesci = [tekst, zdjecia] if odwroc else [zdjecia, tekst]
    return (f'<article class="pdw-karta" style="background:{JASNE};border-radius:40px 12px 40px 40px;padding:clamp(20px,3vw,34px);'
            f'display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:clamp(22px,3vw,40px);'
            f'align-items:center">{"".join(czesci)}</article>')


def hero(d):
    h = d["hero"]
    liczby = "".join(
        f'<div style="min-width:0"><div style="font:800 clamp(18px,2vw,25px)/1.1 Poppins,sans-serif;color:{GRANAT};white-space:nowrap">{x["liczba"]}</div>'
        f'<p style="font:300 13.5px/1.45 Poppins,sans-serif;color:{SZARY};margin:6px 0 0">{x["opis"]}</p></div>'
        for x in h["liczby"])
    z = h["zdjecie"]
    return f'''<header style="padding:48px 0 72px;overflow:hidden">
  <div style="{KONT};display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:56px;align-items:center">
    <div>
      <span style="{NADTYTUL}">{h["nadtytul"]}</span>
      <h1 style="font:800 clamp(34px,5vw,54px)/1.06 Poppins,sans-serif;letter-spacing:-.025em;margin:0 0 22px;color:#111">{h["h1"]}</h1>
      <p style="font:700 clamp(19px,2.4vw,23px)/1.35 Poppins,sans-serif;margin:0 0 18px;color:{TEKST};max-width:520px">{h["lead"]}</p>
      <p style="font:300 16.5px/1.7 Poppins,sans-serif;color:#5F5F5F;max-width:520px;margin:0 0 32px">{h["opis"]}</p>
      <div style="display:flex;flex-wrap:wrap;gap:36px;align-items:center;margin:0 0 40px">
        <a href="#kontakt" style="position:relative;display:inline-block;padding:17px 44px 19px 22px;font:800 17px/1 Poppins,sans-serif;color:{TEKST};text-decoration:none;border-left:7px solid {TEKST};border-bottom:7px solid {TEKST};border-bottom-left-radius:24px">{h["cta"]}</a>
        <a href="#lasery" style="position:relative;display:inline-block;padding:17px 22px 19px 44px;font:800 17px/1 Poppins,sans-serif;color:{GRANAT};text-decoration:none;border-right:7px solid {GRANAT};border-bottom:7px solid {GRANAT};border-bottom-right-radius:24px">{h["cta2"]}</a>
      </div>
      <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 20px;border-top:1px solid #E1E2E8;padding-top:26px">{liczby}</div>
    </div>
    <div><div style="position:relative;border-radius:28px 28px 28px 120px;overflow:hidden;aspect-ratio:{z.get("proporcje", "4 / 5")};background:#EEF1F7">{obraz(z, "duze", True)}</div></div>
  </div>
</header>'''


def sekcja_korzysci(d):
    s = d["korzysci"]
    karty = "".join(
        f'<div class="pdw-karta" style="background:{JASNE};border-radius:36px 10px 36px 36px;padding:28px 28px 30px">'
        f'<h3 style="{H3}">{k["h3"]}</h3><p style="{KARTA_P}">{k["p"]}</p></div>' for k in s["karty"])
    return (f'<section id="korzysci" style="padding:82px 0;scroll-margin-top:56px"><div style="{KONT}">'
            f'{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"))}'
            f'<div style="{SIATKA.format(m=300)}">{karty}</div></div></section>')


def sekcja_maszyn(sid, s, maszyny, tlo="#fff"):
    bloki = "".join(blok_maszyny(m, odwroc=i % 2 == 1) for i, m in enumerate(maszyny))
    return (f'<section id="{sid}" style="padding:82px 0;background:{tlo};scroll-margin-top:56px"><div style="{KONT}">'
            f'{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"), szer=760)}'
            f'<div style="display:flex;flex-direction:column;gap:26px;margin-top:40px">{bloki}</div></div></section>')


def sekcja_kroki(d):
    s = d["kroki"]
    kroki = "".join(
        f'<div style="background:#fff;border-radius:36px 10px 36px 36px;padding:28px">'
        f'<div style="font:800 34px/1 Poppins,sans-serif;color:{GRANAT};margin:0 0 14px">{i}</div>'
        f'<h3 style="{H3}">{k["h3"]}</h3><p style="{KARTA_P}">{k["p"]}</p></div>'
        for i, k in enumerate(s["lista"], 1))
    return (f'<section id="jak" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px"><div style="{KONT}">'
            f'{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"))}'
            f'<div style="{SIATKA.format(m=260)}">{kroki}</div></div></section>')


def sklej(d):
    przygotuj_media()
    arkusz = open(os.path.join(LANDINGI, "arkusz-pdw.html"), encoding="utf-8").read().strip()
    lightbox = open(os.path.join(LANDINGI, "lightbox.html"), encoding="utf-8").read().strip()
    srodek = [hero(d), sekcja_korzysci(d),
              sekcja_maszyn("lasery", d["lasery"], d["lasery"]["maszyny"], tlo="#fff"),
              sekcja_maszyn("fiber", d["fiber"], [d["fiber"]["maszyna"]], tlo="#fff"),
              sekcja_maszyn("frezarki", d["frezarki"], d["frezarki"]["maszyny"], tlo="#fff"),
              sekcja_kroki(d), sekcja_faq(d), sekcja_kontakt(d)]
    tresc = "\n\n".join(srodek)
    return ('<!-- wp:group {"align":"full","style":{"spacing":{"padding":{"top":"0","bottom":"0","left":"0","right":"0"},'
            '"margin":{"top":"0","bottom":"0"}}},"layout":{"type":"default"}} -->\n'
            '<div class="wp-block-group alignfull" style="margin-top:0;margin-bottom:0;padding:0">\n'
            '<!-- wp:html -->\n<div class="pdw">\n' + arkusz + "\n\n" + nb(tresc) + "\n\n" + lightbox
            + '\n\n</div>\n<!-- /wp:html -->\n</div>\n<!-- /wp:group -->\n')


def teksty(d):
    """Widoczne teksty strony do kontroli powtórzeń."""
    out = [d["hero"]["lead"], d["hero"]["opis"], d["yoast"]["metadesc"], d["kontakt"]["p"]]
    out += [d[s]["wstep"] for s in ("korzysci", "lasery", "fiber", "frezarki")]
    out += [k["p"] for k in d["korzysci"]["karty"]] + [k["p"] for k in d["kroki"]["lista"]] + [f["a"] for f in d["faq"]]
    for m in d["lasery"]["maszyny"] + [d["fiber"]["maszyna"]] + d["frezarki"]["maszyny"]:
        out += [m["opis"]] + m["korzysci"]
    return [widoczny_tekst(x) for x in out if x]


def podobienstwo(d):
    def gramy(t, n=7):
        s = re.findall(r"\w+", t.lower())
        return {" ".join(s[i:i + n]) for i in range(len(s) - n + 1)}
    zrodla = {}
    korpus = os.environ.get("PADIR_KORPUS")
    if korpus and os.path.isdir(korpus):
        for f in sorted(os.listdir(korpus)):
            for linia in open(os.path.join(korpus, f), encoding="utf-8"):
                for g in gramy(linia):
                    zrodla.setdefault(g, f.replace(".txt", ""))
    else:
        print("  (brak PADIR_KORPUS, porównuję tylko z landingami)")
    for k in zb.wszystkie_klucze():
        for a in zb.akapity_tresci(zb.wczytaj(k)):
            for g in gramy(a):
                zrodla.setdefault(g, "landing " + k)
    ile = 0
    for t in teksty(d):
        kolizje = {zrodla[g] for g in gramy(t) if g in zrodla}
        if kolizje:
            ile += 1
            print(f"  „{t[:90]}…” powtarza: {', '.join(sorted(kolizje))}")
    print(f"  podobieństwo: {ile} tekstów z powtórzonym ciągiem 7 słów")


def main():
    d = json.load(open(TRESC, encoding="utf-8"))
    t = sklej(d)
    open(os.path.join(HERE, "strona.html"), "w", encoding="utf-8").write(t)
    print(f"strona.html: {len(widoczny_tekst(t).split())} słów, {t.count('<img') - 1} zdjęć, "
          f"{t.count('ramka miejsce')} szarych pól")
    if "--podobienstwo" in sys.argv:
        podobienstwo(d)


if __name__ == "__main__":
    main()
