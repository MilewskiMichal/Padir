#!/usr/bin/env python3
"""Składa stronę „Kariera” (/kariera/) w układzie .pdw.

    python3 zbuduj.py     # tresc.json -> strona.html

Wygląd i części wspólne (zdjęcia, arkusze .pdw, powiększanie zdjęć) bierzemy
z ../szkice/landingi/zbuduj.py, żeby strona wyglądała jak 456 i landingi.
Tekst pochodzi z dokumentu klienta (zrodlo.md) i zostaje słowo w słowo; zmieniona
jest tylko interpunkcja (bez półpauz) i drobne błędy, lista zmian w zrodlo.md.

Nowe ogłoszenie: dopisz kolejny wpis do "ogloszenia". Nieaktualne: usuń wpis.
Strona nie ma formularza 480, bo CV idzie mailem albo telefonem; sprawdzarkę
uruchamiaj z flagą --bez-formularza.
"""
import json
import os
import re
import sys
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
SZKICE = os.path.join(os.path.dirname(HERE), "szkice")
LANDINGI = os.path.join(SZKICE, "landingi")
sys.path.insert(0, LANDINGI)
import zbuduj as zb  # noqa: E402
from zbuduj import (GRANAT, CIEMNY, TEKST, SZARY, JASNE, KONT, NADTYTUL, H2,  # noqa: E402
                    CHEVRON, obraz, nb, widoczny_tekst)

H3_DUZE = f"font:800 clamp(21px,2.4vw,26px)/1.2 Poppins,sans-serif;margin:0 0 18px;color:{TEKST}!important"
PUNKT = "font:300 16px/1.65 Poppins,sans-serif;color:#4A4A50"
DOTYK = "display:inline-block;padding:10px 0;margin:-10px 0"  # większe pole dotyku bez zmiany układu
IKONA_MIEJSCA = (f'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="{GRANAT}" stroke-width="2" '
                 f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:0 0 auto;margin-top:2px">'
                 f'<path d="M12 21s7-6.2 7-11.5a7 7 0 1 0-14 0C5 14.8 12 21 12 21z"></path><circle cx="12" cy="9.5" r="2.5"></circle></svg>')


def media():
    """Zdjęcia z landingów i z parku maszyn (hala)."""
    m = zb.media()
    m.update(json.load(open(os.path.join(SZKICE, "park-maszyn", "media.json"), encoding="utf-8")))


def hero(d):
    h = d["hero"]
    akapity = "".join(f'<p style="font:300 16.5px/1.7 Poppins,sans-serif;color:#5F5F5F;max-width:520px;margin:0 0 {o}px">{a}</p>'
                      for a, o in zip(h["akapity"], [14] * (len(h["akapity"]) - 1) + [32]))
    return f'''<header style="padding:48px 0 72px;overflow:hidden">
  <div style="{KONT};display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:56px;align-items:center">
    <div>
      <span style="{NADTYTUL}">{h["nadtytul"]}</span>
      <h1 style="font:800 clamp(34px,5vw,56px)/1.05 Poppins,sans-serif;letter-spacing:-.025em;margin:0 0 22px;color:#111">{h["h1"]}</h1>
      <p style="font:700 clamp(19px,2.4vw,23px)/1.35 Poppins,sans-serif;margin:0 0 18px;color:{TEKST};max-width:520px;text-wrap:balance">{h["lead"]}</p>
      {akapity}
      <div style="display:flex;flex-wrap:wrap;gap:36px;align-items:center">
        <a href="#ogloszenia" style="position:relative;display:inline-block;padding:17px 44px 19px 22px;font:800 17px/1 Poppins,sans-serif;color:{TEKST};text-decoration:none;border-left:7px solid {TEKST};border-bottom:7px solid {TEKST};border-bottom-left-radius:24px">Zobacz ogłoszenie</a>
        <a href="#aplikuj" style="position:relative;display:inline-block;padding:17px 22px 19px 44px;font:800 17px/1 Poppins,sans-serif;color:{GRANAT};text-decoration:none;border-right:7px solid {GRANAT};border-bottom:7px solid {GRANAT};border-bottom-right-radius:24px">{d["aplikuj"]["h2"].rstrip("?")}</a>
      </div>
    </div>
    <div><div style="position:relative;border-radius:28px 28px 28px 120px;overflow:hidden;aspect-ratio:4 / 5;background:#EEF1F7">{obraz(h["zdjecie"], "duze", True)}</div></div>
  </div>
</header>'''


def lista(punkty):
    return ('<ul style="list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:12px">' + "".join(
        f'<li style="display:flex;gap:14px;align-items:flex-start;{PUNKT}">'
        f'<span aria-hidden="true" style="flex:0 0 auto;width:10px;height:10px;margin-top:8px;border-radius:3px 1px 3px 3px;background:{GRANAT}"></span>'
        f'<span>{p}</span></li>' for p in punkty) + '</ul>')


def rzad(blok, zdjecie_po_lewej):
    """Biała karta z listą obok zdjęcia. Na telefonie zawsze najpierw tekst, potem zdjęcie."""
    karta = (f'<div style="background:#fff;border-radius:36px 10px 36px 36px;padding:clamp(26px,3.4vw,42px);'
             f'display:flex;flex-direction:column;justify-content:center">'
             f'<h3 style="{H3_DUZE}">{blok["h3"]}</h3>{lista(blok["lista"])}</div>')
    zdjecie = (f'<div class="pdk-zdjecie{" pdk-lewe" if zdjecie_po_lewej else ""}" style="position:relative;overflow:hidden;'
               f'border-radius:36px 10px 36px 36px;background:#EEF1F7">{obraz(blok["zdjecie"], "duze")}</div>')
    return f'<div class="pdk-rzad">{karta}{zdjecie}</div>'


def oferta(blok):
    # osobne kafle, nie lista wyliczeniowa, więc bez przecinków i kropki na końcu
    punkty = "".join(
        f'<li style="border-top:3px solid #9FB3E0;padding:16px 0 0;font:300 16px/1.6 Poppins,sans-serif;color:#fff">{p.rstrip(",.")}</li>'
        for p in blok["lista"])
    return (f'<div class="pdk-oferta-blok" style="background:{CIEMNY};border-radius:36px 10px 36px 120px;padding:clamp(30px,4vw,52px) clamp(26px,4vw,52px) clamp(48px,6vw,64px)">'
            f'<h3 style="font:800 clamp(21px,2.4vw,26px)/1.2 Poppins,sans-serif;margin:0 0 28px;color:#fff!important">{blok["h3"]}</h3>'
            f'<ul class="pdk-oferta" style="list-style:none;margin:0;padding:0">{punkty}</ul></div>')


def ogloszenie(o):
    return (f'<article id="{o["id"]}" style="scroll-margin-top:56px">'
            f'<h2 style="{H2};line-height:1.2;text-wrap:balance">{o["stanowisko"].replace(" (k/m)", "&nbsp;(k/m)")}</h2>'
            f'<p style="display:flex;gap:10px;align-items:flex-start;font:400 16px/1.5 Poppins,sans-serif;color:#4A4A50;margin:0 0 36px">'
            f'{IKONA_MIEJSCA}<span><strong style="font-weight:600;color:{TEKST}">Miejsce pracy:</strong> {o["miejsce"]}</span></p>'
            f'<div style="display:flex;flex-direction:column;gap:22px">{rzad(o["zajecia"], False)}{rzad(o["oczekiwania"], True)}'
            f'{oferta(o["oferta"])}</div></article>')


def sekcja_ogloszen(d):
    bloki = "".join(ogloszenie(o) for o in d["ogloszenia"])
    return (f'<section id="ogloszenia" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px"><div style="{KONT}">'
            f'<span style="{NADTYTUL}">Aktualnie szukamy</span>'
            f'<div style="display:flex;flex-direction:column;gap:72px">{bloki}</div></div></section>')


def sekcja_aplikuj(d):
    a = d["aplikuj"]
    tel = re.sub(r"[^\d+]", "", d["telefon"])
    # przy jednym ogłoszeniu temat maila wpisuje się sam; przy kilku zostawiamy go kandydatowi
    temat = f'?subject={quote(d["ogloszenia"][0]["temat_maila"], safe="")}' if len(d["ogloszenia"]) == 1 else ""
    etykieta = f"font:600 11px/1.3 Poppins,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:{GRANAT};margin:0 0 8px"
    duzy = f"font:800 clamp(20px,2.4vw,26px)/1.25 Poppins,sans-serif;color:{TEKST};text-decoration:none;{DOTYK}"
    return f'''<section id="aplikuj" style="padding:82px 0;scroll-margin-top:56px">
  <div style="{KONT};display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:clamp(36px,5vw,64px);align-items:center">
    <div>
      <span style="{NADTYTUL}">{a["nad"]}</span>
      <h2 style="{H2}">{a["h2"]}</h2>
      <p style="font:300 17px/1.65 Poppins,sans-serif;color:{SZARY};margin:0 0 32px;max-width:520px">{a["lead"]}</p>
      <div style="border-left:7px solid {GRANAT};padding:2px 0 2px 22px;margin:0 0 26px">
        <div style="{etykieta}">{a["mail"]}</div>
        <a href="mailto:{d["email"]}{temat}" style="{duzy}">{d["email"]}</a>
        <p style="font:300 14.5px/1.6 Poppins,sans-serif;color:{SZARY};margin:6px 0 0">{a["mail_dopisek"]}</p>
      </div>
      <div style="border-left:7px solid {GRANAT};padding:2px 0 2px 22px">
        <div style="{etykieta}">{a["tel"]}</div>
        <a href="tel:{tel}" style="{duzy};white-space:nowrap">{d["telefon"]}</a>
      </div>
    </div>
    <div style="background:{JASNE};border-radius:36px 10px 36px 36px;padding:clamp(26px,3.4vw,42px)">
      <p style="font:700 17px/1.45 Poppins,sans-serif;color:{TEKST};margin:0 0 14px;text-wrap:balance">{a["klauzula_wstep"]}</p>
      <p style="font:300 15px/1.75 Poppins,sans-serif;color:#4A4A50;margin:0">{a["klauzula"]}</p>
    </div>
  </div>
</section>'''


def sekcja_inne(d):
    s = d["inne"]
    slowa = s["cta"].rsplit(" ", 1)
    return (f'<section style="padding:0 0 92px"><div style="{KONT}"><div style="background:{JASNE};border-radius:40px 12px 40px 40px;'
            f'padding:clamp(28px,4vw,52px)"><h2 style="font:700 clamp(22px,2.8vw,30px)/1.25 Poppins,sans-serif;letter-spacing:-.01em;'
            f'margin:0 0 14px;color:{TEKST};max-width:820px">{s["h2"]}</h2>'
            f'<p style="font:300 17px/1.65 Poppins,sans-serif;color:{SZARY};margin:0 0 22px;max-width:700px">{s["p"]}</p>'
            f'<a href="mailto:{d["email"]}" style="font:800 17px/1.4 Poppins,sans-serif;color:{GRANAT};text-decoration:none;{DOTYK}">{slowa[0]} '
            f'<span style="white-space:nowrap">{slowa[1]}{CHEVRON}</span></a></div></div></section>')


ARKUSZ = '''<style data-no-optimize="1" data-no-minify="1" data-no-ucss="1">
/* kariera: rzędy karta + zdjęcie, na telefonie jedno pod drugim */
.pdw .pdk-rzad{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:22px}
.pdw .pdk-rzad:has(.pdk-lewe){grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}
.pdw .pdk-zdjecie{min-height:340px}
.pdw .pdk-zdjecie img{position:absolute;inset:0}
.pdw .pdk-lewe{order:-1}
.pdw .pdk-oferta{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:30px 28px}
.pdw .pdk-oferta li{grid-column:span 2}
.pdw .pdk-oferta li:nth-child(5n+4),.pdw .pdk-oferta li:nth-child(5n){grid-column:span 3}
@media (max-width:781px){
.pdw .pdk-rzad,.pdw .pdk-rzad:has(.pdk-lewe){grid-template-columns:minmax(0,1fr)}
.pdw .pdk-lewe{order:0}
.pdw .pdk-zdjecie{min-height:0;aspect-ratio:4 / 3}
.pdw .pdk-oferta{grid-template-columns:minmax(0,1fr);gap:18px}
.pdw .pdk-oferta-blok{border-bottom-left-radius:72px!important;padding-bottom:60px!important}
.pdw .pdk-oferta li,.pdw .pdk-oferta li:nth-child(5n+4),.pdw .pdk-oferta li:nth-child(5n){grid-column:auto}
}
</style>'''


def sklej(d):
    media()
    czytaj = lambda n: open(os.path.join(LANDINGI, n), encoding="utf-8").read().strip()  # noqa: E731
    tresc = "\n\n".join([hero(d), sekcja_ogloszen(d), sekcja_aplikuj(d), sekcja_inne(d)])
    return ('<!-- wp:group {"align":"full","style":{"spacing":{"padding":{"top":"0","bottom":"0","left":"0","right":"0"},'
            '"margin":{"top":"0","bottom":"0"}}},"layout":{"type":"default"}} -->\n'
            '<div class="wp-block-group alignfull" style="margin-top:0;margin-bottom:0;padding:0">\n'
            '<!-- wp:html -->\n<div class="pdw">\n' + czytaj("arkusz-pdw.html") + "\n" + ARKUSZ + "\n\n" + nb(tresc)
            + "\n\n" + czytaj("lightbox.html") + '\n\n</div>\n<!-- /wp:html -->\n</div>\n<!-- /wp:group -->\n')


def main():
    d = json.load(open(os.path.join(HERE, "tresc.json"), encoding="utf-8"))
    t = sklej(d)
    open(os.path.join(HERE, "strona.html"), "w", encoding="utf-8").write(t)
    print(f"strona.html: {len(widoczny_tekst(t).split())} słów, {t.count('<img') - 1} zdjęć")


if __name__ == "__main__":
    main()
