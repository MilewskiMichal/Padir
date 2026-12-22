#!/usr/bin/env python3
"""Składa stronę „Kariera” (/kariera/) i strony ofert pracy (/kariera/<slug>/) w układzie .pdw.

    python3 zbuduj.py     # tresc.json -> strona.html i oferty/<slug>.html

/kariera/ to krótka strona z klikalnymi kartami aktywnych ofert. Cała treść ogłoszenia
i „Jak aplikować?” są na stronie oferty, która ma własny adres (rodzic: strona Kariera).

Wygląd i części wspólne (zdjęcia, arkusze .pdw, powiększanie zdjęć) bierzemy
z ../szkice/landingi/zbuduj.py, żeby strony wyglądały jak 456 i landingi.
Tekst pochodzi z dokumentu klienta (zrodlo.md) i zostaje słowo w słowo; zmieniona
jest tylko interpunkcja (bez półpauz) i drobne błędy, lista zmian w zrodlo.md.

Nowa oferta: dopisz kolejny wpis do "ogloszenia". Nieaktualna: usuń wpis, a publikacja.py
przypomni, że jej strona jest jeszcze opublikowana.
Strony nie mają formularza 480, bo CV idzie mailem albo telefonem; sprawdzarkę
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

H2_KARTY = f"font:800 clamp(21px,2.4vw,26px)/1.2 Poppins,sans-serif;margin:0 0 18px;color:{TEKST}!important"
PUNKT = "font:300 16px/1.65 Poppins,sans-serif;color:#4A4A50"
DOTYK = "display:inline-block;padding:10px 0;margin:-10px 0"  # większe pole dotyku bez zmiany układu


def media():
    """Zdjęcia z landingów, z parku maszyn (hala) i własne tej strony (media.json obok)."""
    m = zb.media()
    for katalog in (os.path.join(SZKICE, "park-maszyn"), HERE):
        m.update(json.load(open(os.path.join(katalog, "media.json"), encoding="utf-8")))


def hero(d):
    h = d["hero"]
    akapity = "".join(f'<p style="font:300 16.5px/1.7 Poppins,sans-serif;color:#5F5F5F;max-width:520px;margin:0 0 {o}px">{a}</p>'
                      for a, o in zip(h["akapity"], [14] * (len(h["akapity"]) - 1) + [32]))
    return f'''<header style="padding:48px 0 72px;overflow:hidden">
  <div class="pdk-hero" style="{KONT}">
    <div>
      <span style="{NADTYTUL}">{h["nadtytul"]}</span>
      <h1 style="font:800 clamp(34px,5vw,56px)/1.05 Poppins,sans-serif;letter-spacing:-.025em;margin:0 0 22px;color:#111">{h["h1"]}</h1>
      <p style="font:700 clamp(19px,2.4vw,23px)/1.35 Poppins,sans-serif;margin:0 0 18px;color:{TEKST};max-width:520px;text-wrap:balance">{h["lead"]}</p>
      {akapity}
      <div style="display:flex;flex-wrap:wrap;gap:36px;align-items:center">
        <a href="#oferty" style="position:relative;display:inline-block;padding:17px 44px 19px 22px;font:800 17px/1 Poppins,sans-serif;color:{TEKST};text-decoration:none;border-left:7px solid {TEKST};border-bottom:7px solid {TEKST};border-bottom-left-radius:24px">{naglowek_ofert(d)}</a>
        <a href="#napisz" style="position:relative;display:inline-block;padding:17px 22px 19px 44px;font:800 17px/1 Poppins,sans-serif;color:{GRANAT};text-decoration:none;border-right:7px solid {GRANAT};border-bottom:7px solid {GRANAT};border-bottom-right-radius:24px">{h["cta2"]}</a>
      </div>
    </div>
    <div><div style="position:relative;border-radius:28px 28px 28px clamp(64px,9vw,120px);overflow:hidden;aspect-ratio:3 / 2;background:#EEF1F7">{obraz(h["zdjecie"], "duze", True)}</div></div>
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
             f'<h2 style="{H2_KARTY}">{blok["h3"]}</h2>{lista(blok["lista"])}</div>')
    zdjecie = (f'<div class="pdk-zdjecie{" pdk-lewe" if zdjecie_po_lewej else ""}" style="position:relative;overflow:hidden;'
               f'border-radius:36px 10px 36px 36px;background:#EEF1F7">{obraz(blok["zdjecie"], "duze")}</div>')
    return f'<div class="pdk-rzad">{karta}{zdjecie}</div>'


def oferta(blok):
    # osobne kafle, nie lista wyliczeniowa, więc bez przecinków i kropki na końcu
    punkty = "".join(
        f'<li style="border-top:3px solid #9FB3E0;padding:16px 0 0;font:300 16px/1.6 Poppins,sans-serif;color:#fff">{p.rstrip(",.")}</li>'
        for p in blok["lista"])
    return (f'<div class="pdk-oferta-blok" style="background:{CIEMNY};border-radius:36px 10px 36px 120px;padding:clamp(30px,4vw,52px) clamp(26px,4vw,52px) clamp(48px,6vw,64px)">'
            f'<h2 style="font:800 clamp(21px,2.4vw,26px)/1.2 Poppins,sans-serif;margin:0 0 28px;color:#fff!important">{blok["h3"]}</h2>'
            f'<ul class="pdk-oferta" style="list-style:none;margin:0;padding:0">{punkty}</ul></div>')


def naglowek_ofert(d):
    return d["oferty"]["h2_jedna" if len(d["ogloszenia"]) == 1 else "h2_wiele"]


def adres(d, o):
    return f'/{d["slug"]}/{o["slug"]}/'


def karta_oferty(d, o):
    """Klikalna w całości: link jest w tytule, a jego ::after przykrywa kartę (.pdk-oferta-link)."""
    s = d["oferty"]
    slowa = s["link"].rsplit(" ", 1)
    fakty = "".join(f'<li style="font:400 15.5px/1.55 Poppins,sans-serif;color:#4A4A50">'
                    f'<strong style="font-weight:600;color:{TEKST}">{a}:</strong> {b}</li>' for a, b in o["w_skrocie"])
    return (f'<article class="pdw-karta pdk-karta" style="position:relative;background:#fff;border-radius:40px 12px 40px 40px;overflow:hidden">'
            f'<div class="pdk-karta-zdjecie" style="position:relative;overflow:hidden;background:#EEF1F7">{obraz(o["zdjecie_karty"], "duze", zoom=False)}</div>'
            f'<div style="padding:clamp(26px,3.6vw,46px);display:flex;flex-direction:column;justify-content:center;align-items:flex-start">'
            f'<span style="font:600 11px/1.3 Poppins,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:{GRANAT};'
            f'background:#E8EDF7;padding:7px 12px;border-radius:12px 3px 12px 12px;margin:0 0 16px">{s["h2_jedna"]}</span>'
            f'<h3 style="font:800 clamp(22px,2.8vw,30px)/1.2 Poppins,sans-serif;letter-spacing:-.01em;margin:0 0 18px;color:{TEKST}!important;text-wrap:balance">'
            f'<a class="pdk-oferta-link" href="{adres(d, o)}" style="color:inherit;text-decoration:none">{tytul(o)}</a></h3>'
            f'<ul style="list-style:none;margin:0 0 24px;padding:0;display:flex;flex-direction:column;gap:6px">{fakty}</ul>'
            f'<span aria-hidden="true" style="font:800 17px/1.4 Poppins,sans-serif;color:{GRANAT}">{slowa[0]} '
            f'<span style="white-space:nowrap">{slowa[1]}{CHEVRON}</span></span></div></article>')


def tytul(o):
    # „CNC” nie zostaje samo w ostatnim wierszu, a „/” nie zaczyna wiersza
    return o["stanowisko"].replace(" / ", "&nbsp;/ ").replace(" CNC", "&nbsp;CNC")


def sekcja_ofert(d):
    s = d["oferty"]
    karty = "".join(karta_oferty(d, o) for o in d["ogloszenia"])
    return (f'<section id="oferty" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px"><div style="{KONT}">'
            f'<span style="{NADTYTUL}">{s["nad"]}</span><h2 style="{H2};margin-bottom:36px">{naglowek_ofert(d)}</h2>'
            f'<div style="display:flex;flex-direction:column;gap:26px">{karty}</div></div></section>')


def hero_oferty(d, o):
    fakty = "".join(
        f'<div style="border-top:1px solid #E1E2E8;padding:12px 0"><dt style="font:600 11px/1.3 Poppins,sans-serif;letter-spacing:.1em;'
        f'text-transform:uppercase;color:{GRANAT};margin:0 0 5px">{a}</dt><dd style="font:400 16px/1.5 Poppins,sans-serif;color:{TEKST};margin:0">{b}</dd></div>'
        for a, b in o["w_skrocie"])
    return f'''<header style="padding:40px 0 72px;overflow:hidden">
  <div style="{KONT};display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:56px;align-items:center">
    <div>
      <nav aria-label="Ścieżka" style="font:400 13px/1.5 Poppins,sans-serif;margin:0 0 26px"><a href="/{d["slug"]}/" style="color:{SZARY};text-decoration:none;{DOTYK}">{d["tytul"]}</a><span aria-hidden="true" style="color:#8A8A94;margin:0 8px">/</span><span style="color:{TEKST}">{o["temat_maila"]}</span></nav>
      <span style="{NADTYTUL}">{d["oferty"]["h2_jedna"]}</span>
      <h1 style="font:800 clamp(30px,4.1vw,46px)/1.12 Poppins,sans-serif;letter-spacing:-.02em;margin:0 0 28px;color:#111;text-wrap:balance">{tytul(o)}</h1>
      <dl style="margin:0 0 34px;max-width:520px;border-bottom:1px solid #E1E2E8">{fakty}</dl>
      <a href="#aplikuj" style="position:relative;display:inline-block;padding:17px 44px 19px 22px;font:800 17px/1 Poppins,sans-serif;color:{TEKST};text-decoration:none;border-left:7px solid {TEKST};border-bottom:7px solid {TEKST};border-bottom-left-radius:24px">{d["aplikuj"]["h2"].rstrip("?")}</a>
    </div>
    <div><div style="position:relative;border-radius:28px 28px 28px 120px;overflow:hidden;aspect-ratio:4 / 5;background:#EEF1F7">{obraz(o["zdjecie_hero"], "duze", True)}</div></div>
  </div>
</header>'''


def sekcja_tresci_oferty(o):
    return (f'<section id="oferta" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px"><div style="{KONT};'
            f'display:flex;flex-direction:column;gap:22px">{rzad(o["zajecia"], False)}{rzad(o["oczekiwania"], True)}'
            f'{oferta(o["oferta"])}</div></section>')


def sekcja_aplikuj(d, o):
    a = d["aplikuj"]
    tel = re.sub(r"[^\d+]", "", d["telefon"])
    temat = f'?subject={quote(o["temat_maila"], safe="")}'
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
    {ramka_klauzuli(d, JASNE)}
  </div>
</section>'''


def ramka_klauzuli(d, tlo):
    a = d["aplikuj"]
    return (f'<div style="background:{tlo};border-radius:36px 10px 36px 36px;padding:clamp(26px,3.4vw,42px)">'
            f'<p style="font:700 17px/1.45 Poppins,sans-serif;color:{TEKST};margin:0 0 14px;text-wrap:balance">{a["klauzula_wstep"]}</p>'
            f'<p style="font:300 15px/1.75 Poppins,sans-serif;color:#4A4A50;margin:0">{a["klauzula"]}</p></div>')


def sekcja_inne(d):
    s = d["inne"]
    slowa = s["cta"].rsplit(" ", 1)
    return (f'<section id="napisz" style="padding:82px 0 92px;scroll-margin-top:56px"><div style="{KONT};display:grid;'
            f'grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:clamp(36px,5vw,64px);align-items:center"><div>'
            f'<h2 style="font:700 clamp(22px,2.8vw,30px)/1.25 Poppins,sans-serif;letter-spacing:-.01em;margin:0 0 14px;color:{TEKST};text-wrap:balance">{s["h2"]}</h2>'
            f'<p style="font:300 17px/1.65 Poppins,sans-serif;color:{SZARY};margin:0 0 22px;max-width:520px">{s["p"]}</p>'
            f'<a href="mailto:{d["email"]}" style="font:800 17px/1.4 Poppins,sans-serif;color:{GRANAT};text-decoration:none;{DOTYK}">{slowa[0]} '
            f'<span style="white-space:nowrap">{slowa[1]}{CHEVRON}</span></a></div>{ramka_klauzuli(d, JASNE)}</div></section>')


ARKUSZ = '''<style data-no-optimize="1" data-no-minify="1" data-no-ucss="1">
/* kariera: poziome zdjęcie w nagłówku, cały napis musi być widoczny */
.pdw .pdk-hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:56px;align-items:center}
/* kariera: karty ofert (cała karta to jeden link) */
.pdw .pdk-karta{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr)}
.pdw .pdk-karta-zdjecie{min-height:340px}
.pdw .pdk-karta-zdjecie img{position:absolute;inset:0}
.pdw .pdk-oferta-link::after{content:"";position:absolute;inset:0;z-index:1;border-radius:40px 12px 40px 40px}
.pdw .pdk-oferta-link:focus-visible{outline:none}
.pdw .pdk-oferta-link:focus-visible::after{outline:3px solid #12388C;outline-offset:-3px}
/* oferta: rzędy karta + zdjęcie, na telefonie jedno pod drugim */
.pdw .pdk-rzad{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:22px}
.pdw .pdk-rzad:has(.pdk-lewe){grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}
.pdw .pdk-zdjecie{min-height:340px}
.pdw .pdk-zdjecie img{position:absolute;inset:0}
.pdw .pdk-lewe{order:-1}
.pdw .pdk-oferta{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:30px 28px}
.pdw .pdk-oferta li{grid-column:span 2}
.pdw .pdk-oferta li:nth-child(5n+4),.pdw .pdk-oferta li:nth-child(5n){grid-column:span 3}
@media (max-width:781px){
.pdw .pdk-karta,.pdw .pdk-hero{grid-template-columns:minmax(0,1fr)}
.pdw .pdk-karta-zdjecie{min-height:0;aspect-ratio:16 / 10}
.pdw .pdk-rzad,.pdw .pdk-rzad:has(.pdk-lewe){grid-template-columns:minmax(0,1fr)}
.pdw .pdk-lewe{order:0}
.pdw .pdk-zdjecie{min-height:0;aspect-ratio:4 / 3}
.pdw .pdk-oferta{grid-template-columns:minmax(0,1fr);gap:18px}
.pdw .pdk-oferta-blok{border-bottom-left-radius:72px!important;padding-bottom:60px!important}
.pdw .pdk-oferta li,.pdw .pdk-oferta li:nth-child(5n+4),.pdw .pdk-oferta li:nth-child(5n){grid-column:auto}
}
</style>'''


def opakuj(sekcje):
    czytaj = lambda n: open(os.path.join(LANDINGI, n), encoding="utf-8").read().strip()  # noqa: E731
    return ('<!-- wp:group {"align":"full","style":{"spacing":{"padding":{"top":"0","bottom":"0","left":"0","right":"0"},'
            '"margin":{"top":"0","bottom":"0"}}},"layout":{"type":"default"}} -->\n'
            '<div class="wp-block-group alignfull" style="margin-top:0;margin-bottom:0;padding:0">\n'
            '<!-- wp:html -->\n<div class="pdw">\n' + czytaj("arkusz-pdw.html") + "\n" + ARKUSZ + "\n\n" + nb("\n\n".join(sekcje)).replace("ul. ", "ul.&nbsp;")
            + "\n\n" + czytaj("lightbox.html") + '\n\n</div>\n<!-- /wp:html -->\n</div>\n<!-- /wp:group -->\n')


def strony(d):
    """{ścieżka pliku: html}: lista ofert i po jednej stronie na ofertę."""
    media()
    wynik = {"strona.html": opakuj([hero(d), sekcja_ofert(d), sekcja_inne(d)])}
    for o in d["ogloszenia"]:
        wynik[f'oferty/{o["slug"]}.html'] = opakuj([hero_oferty(d, o), sekcja_tresci_oferty(o), sekcja_aplikuj(d, o)])
    return wynik


def main():
    d = json.load(open(os.path.join(HERE, "tresc.json"), encoding="utf-8"))
    os.makedirs(os.path.join(HERE, "oferty"), exist_ok=True)
    for plik, t in strony(d).items():
        open(os.path.join(HERE, plik), "w", encoding="utf-8").write(t)
        print(f"{plik}: {len(widoczny_tekst(t).split())} słów, {t.count('<img') - 1} zdjęć")


if __name__ == "__main__":
    main()
