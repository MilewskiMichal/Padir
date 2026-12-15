#!/usr/bin/env python3
"""Skleja proste landingi produktowe i materiałowe pod /grawerowanie-laserowe/.

    python3 zbuduj.py                 # wszystkie strony z tresci/*.json
    python3 zbuduj.py kieliszki noze  # tylko wybrane klucze
    python3 zbuduj.py --podobienstwo  # dodatkowo: powtórzone zdania wobec korpusu

Każda strona to plik `tresci/<klucz>.json` (treść i zdjęcia), a wynik trafia do
`<klucz>/strona.html`. Wygląd jest ten sam co na /grawerowanie-laserowe/ (456):
kontener `.pdw`, arkusze z 456 (`arkusz-pdw.html`), powiększanie zdjęć
(`lightbox.html`) i formularz [contact-form-7 id="480"].

Zdjęcia biorą adresy i wymiary z `media.json` (pobrane z biblioteki mediów,
id -> plik i rozmiary pośrednie). Brakujące zdjęcie oznaczamy w treści jako
{"miejsce": "co ma być na zdjęciu"} i wtedy w szkicu stoi szare pole
`ramka miejsce`; sprawdzarka puści je tylko z --szkic.

Hierarchia adresów:
  /grawerowanie-laserowe/przedmioty/          hub „przedmioty”, rodzic 456
  /grawerowanie-laserowe/przedmioty/<slug>/   landing produktu
  /materialy-do-grawerowania/                 hub materiałów: nowa treść istniejącej strony 1212
  /materialy-do-grawerowania/<slug>/          landing materiału (rodzic 1212)
"""
import copy
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
TRESCI = os.path.join(HERE, "tresci")
BAZA = "/grawerowanie-laserowe"

GRANAT, CIEMNY, TEKST, SZARY, JASNE = "#12388C", "#16264D", "#141414", "#6B6B6B", "#F5F5F5"
KONT = "max-width:1220px;margin:0 auto;padding:0 24px"
NADTYTUL = (f"display:inline-block;font:600 13px/1 Poppins,sans-serif;letter-spacing:.14em;"
            f"text-transform:uppercase;color:{GRANAT};margin:0 0 14px")
H2 = f"font:700 clamp(26px,3.8vw,38px)/1.12 Poppins,sans-serif;letter-spacing:-.01em;margin:0 0 14px;color:{TEKST}"
WSTEP = f"font:300 17px/1.65 Poppins,sans-serif;color:{SZARY};margin:0"
AKAPIT = "font:300 16px/1.75 Poppins,sans-serif;color:#4A4A50;margin:0 0 16px"
H3 = f"font:700 18px/1.3 Poppins,sans-serif;margin:0 0 8px;color:{TEKST}!important"
KARTA_P = f"font:300 14.5px/1.65 Poppins,sans-serif;color:{SZARY};margin:0"
SIATKA = "display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,{m}px),1fr));gap:22px;margin-top:40px"
CHEVRON = (f'<svg viewBox="0 0 36 40" width="16" height="18" fill="none" stroke="{GRANAT}" stroke-width="6" '
           f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:inline-block;'
           f'vertical-align:-3px;margin-left:6px"><polyline points="6,6 20,20 6,34"></polyline>'
           f'<polyline points="18,6 32,20 18,34"></polyline></svg>')

_media = None


def media():
    global _media
    if _media is None:
        _media = json.load(open(os.path.join(HERE, "media.json"), encoding="utf-8"))
    return _media


def nb(tekst):
    """Twarda spacja po jednoliterowych wyrazach, tylko w tekście poza znacznikami."""
    def w_tekscie(m):
        t = m.group(0)
        for _ in range(2):
            t = re.sub(r'(^|[\s(„>])([aiouwzAIOUWZ]) ', '\\1\\2 ', t)
        return t
    return re.sub(r'>[^<]+', w_tekscie, tekst)


def e(t):
    """Tekst do atrybutu (alt): bez znaczników, z encjami."""
    return html.escape(re.sub(r"<[^>]+>", "", t), quote=True)


def link_ze_strzalka(href, tekst):
    slowa = tekst.rsplit(" ", 1)
    przed = (slowa[0] + " ") if len(slowa) == 2 else ""
    return (f'<a href="{href}" style="display:inline-block;align-self:flex-start;margin-top:auto;'
            f'font:800 15px/1.4 Poppins,sans-serif;color:{GRANAT};text-decoration:none">{przed}'
            f'<span style="white-space:nowrap">{slowa[-1]}{CHEVRON}</span></a>')


ZOOM = " data-pdw-zoom"

# Grafiki zamiast zdjęć ({"grafika": klucz}), gdy nie mamy żadnego zdjęcia z pracowni.
# To rysunki, nie zdjęcia, więc nie udają realizacji; do podmiany, gdy Padir dośle zdjęcia.
GRAFIKI = {
    "filizanka": (
        '<svg viewBox="0 0 240 160" width="58%" style="max-width:260px;height:auto" fill="none" stroke="#12388C" '
        'stroke-width="5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        '<ellipse cx="112" cy="134" rx="86" ry="12"/>'
        '<path d="M58 46h108v42c0 22-18 38-40 38H98c-22 0-40-16-40-38z"/>'
        '<path d="M166 58h12c12 0 20 9 20 19s-8 19-20 19h-14"/>'
        '<circle cx="112" cy="84" r="16" stroke-width="3" stroke-dasharray="3 5"/>'
        '<path d="M92 30c0-8 8-8 8-16M112 30c0-8 8-8 8-16M132 30c0-8 8-8 8-16" stroke-width="3"/></svg>'),
}


def obraz(z, rozmiar="srednie", hero=False, pozycja=None, dopasuj="cover", zoom=True):
    """<img> z biblioteki mediów albo szare pole na brakujące zdjęcie (zoom=False: bez powiększenia po kliknięciu)."""
    if "grafika" in z:
        return (f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;'
                f'background:#E8EDF7">{GRAFIKI[z["grafika"]]}</div>')
    if "miejsce" in z:
        return (f'<div class="ramka miejsce" style="position:absolute;inset:0;background:#E4E5EA;display:flex;'
                f'align-items:center;justify-content:center;text-align:center;padding:24px;'
                f'font:600 14px/1.5 Poppins,sans-serif;color:#6F6F7C">Miejsce na zdjęcie: {z["miejsce"]}</div>')
    m = media()[str(z["id"])]
    src = (m.get(rozmiar) or m.get("srednie") or {}).get("url") or m["plik"]
    styl = f"width:100%;height:100%;object-fit:{dopasuj};display:block"
    if pozycja or z.get("pozycja"):
        styl += f";object-position:{pozycja or z['pozycja']}"
    lad = ('loading="eager" fetchpriority="high" data-no-lazy="1"' if hero else 'loading="lazy"')
    return (f'<img src="{src}" alt="{e(z["alt"])}" style="{styl}" {lad} decoding="async"{ZOOM if zoom else ""}>')


def hub_po_slugu(slug):
    """Treść huba, którego slug jest rodzicem landingu (przedmioty, materialy-do-grawerowania)."""
    for k in wszystkie_klucze():
        d = wczytaj(k)
        if d.get("hub") and d["slug"] == slug:
            return d
    raise SystemExit(f"nie ma huba o slugu {slug}")


def okruszki(d):
    czlony = [f'<a href="{BAZA}/" style="color:{SZARY};text-decoration:none">Grawerowanie laserowe</a>']
    if d["rodzic"] not in ("456", "0"):
        hub = hub_po_slugu(d["rodzic"])
        czlony.append(f'<a href="{adres(hub)}" style="color:{SZARY};text-decoration:none">'
                      f'{hub["okruszek"]}</a>')
    czlony.append(f'<span style="color:{TEKST}">{d["okruszek"]}</span>')
    sep = f'<span aria-hidden="true" style="color:#8A8A94;margin:0 8px">/</span>'
    return (f'<nav aria-label="Ścieżka" style="font:400 13px/1.5 Poppins,sans-serif;margin:0 0 26px">'
            + sep.join(czlony) + '</nav>')


def hero(d):
    zd = d["hero"]["zdjecia"]
    if len(zd) == 1:
        kafle = (f'<div style="position:relative;border-radius:28px 28px 28px 120px;overflow:hidden;aspect-ratio:{zd[0].get("proporcje", "4 / 3")};'
                 f'background:{zd[0].get("tlo", "#EEF1F7")}">{obraz(zd[0], "duze", True, dopasuj=zd[0].get("dopasuj", "cover"))}</div>')
    else:
        rogi = ["28px 8px 8px 90px", "8px 28px 28px 8px"]
        kafle = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px">' + "".join(
            f'<div style="position:relative;border-radius:{rogi[i % 2]};overflow:hidden;aspect-ratio:3 / 4;'
            f'background:{z.get("tlo", "#EEF1F7")}">{obraz(z, "duze", True, dopasuj=z.get("dopasuj", "cover"))}</div>'
            for i, z in enumerate(zd[:2])) + '</div>')
    h = d["hero"]
    cta2 = ""
    if d.get("hub") or d.get("zdjecia"):
        cta2 = f'''<a href="#zdjecia" style="position:relative;display:inline-block;padding:17px 22px 19px 44px;font:800 17px/1 Poppins,sans-serif;color:{GRANAT};text-decoration:none;border-right:7px solid {GRANAT};border-bottom:7px solid {GRANAT};border-bottom-right-radius:24px">{h.get("cta2", "Zobacz zdjęcia")}</a>'''
    return f'''<header style="padding:40px 0 72px;overflow:hidden">
  <div style="{KONT};display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:56px;align-items:center">
    <div>
      {okruszki(d)}
      <span style="{NADTYTUL}">{h["nadtytul"]}</span>
      <h1 style="font:800 clamp(34px,5vw,56px)/1.05 Poppins,sans-serif;letter-spacing:-.025em;margin:0 0 22px;color:#111">{h["h1"]}</h1>
      <p style="font:700 clamp(19px,2.4vw,23px)/1.35 Poppins,sans-serif;margin:0 0 18px;color:{TEKST};max-width:500px">{h["lead"]}</p>
      <p style="font:300 16.5px/1.7 Poppins,sans-serif;color:#5F5F5F;max-width:490px;margin:0 0 32px">{h["opis"]}</p>
      <div style="display:flex;flex-wrap:wrap;gap:36px;align-items:center">
        <a href="#kontakt" style="position:relative;display:inline-block;padding:17px 44px 19px 22px;font:800 17px/1 Poppins,sans-serif;color:{TEKST};text-decoration:none;border-left:7px solid {TEKST};border-bottom:7px solid {TEKST};border-bottom-left-radius:24px">{h.get("cta", "Zapytaj o wycenę")}</a>
        {cta2}
      </div>
    </div>
    <div>{kafle}</div>
  </div>
</header>'''


def naglowek_sekcji(nad, h2, wstep=None, szer=700):
    return (f'<div style="max-width:{szer}px"><span style="{NADTYTUL}">{nad}</span>'
            f'<h2 style="{H2}">{h2}</h2>' + (f'<p style="{WSTEP}">{wstep}</p>' if wstep else "") + '</div>')


def sekcja_co(d):
    s = d["co"]
    karty = "".join(
        f'<div style="background:#fff;border-radius:34px 10px 34px 34px;padding:28px 28px 30px">'
        f'<h3 style="{H3}">{k["h3"]}</h3><p style="{KARTA_P}">{k["p"]}</p></div>' for k in s["karty"])
    return (f'<section id="co" style="padding:78px 0;background:{JASNE};scroll-margin-top:56px">'
            f'<div style="{KONT}">{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"))}'
            f'<div style="{SIATKA.format(m=250)}">{karty}</div></div></section>')


def sekcja_zdjecia(d):
    if not d.get("zdjecia"):
        return ""
    s = d["zdjecia"]
    kafle = []
    for z in s["lista"]:
        kafle.append(
            f'<figure class="pdw-karta" style="margin:0;background:{JASNE};border-radius:34px 10px 34px 34px;overflow:hidden;display:flex;flex-direction:column">'
            f'<div style="position:relative;aspect-ratio:4 / 3;overflow:hidden;background:{z.get("tlo", "#EEF1F7")}">'
            f'{obraz(z, dopasuj=z.get("dopasuj", "cover"))}</div>'
            f'<figcaption style="padding:18px 22px 22px;font:400 14px/1.55 Poppins,sans-serif;color:#4A4A50">{z["podpis"]}</figcaption></figure>')
    return (f'<section id="zdjecia" style="padding:82px 0;scroll-margin-top:56px"><div style="{KONT}">'
            f'{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"))}'
            f'<div style="{SIATKA.format(m=280).replace("auto-fit", "auto-fill")}">{"".join(kafle)}</div></div></section>')


def sekcja_jak(d):
    s = d["jak"]
    akapity = "".join(f'<p style="{AKAPIT}">{p}</p>' for p in s["akapity"])
    punkty = ""
    if s.get("punkty"):
        punkty = ('<ul style="list-style:none;margin:8px 0 0;padding:0;display:flex;flex-direction:column;gap:12px">' + "".join(
            f'<li style="display:flex;gap:14px;align-items:flex-start;font:300 15.5px/1.6 Poppins,sans-serif;color:#4A4A50">'
            f'<span aria-hidden="true" style="flex:0 0 auto;width:10px;height:10px;margin-top:8px;border-radius:3px 1px 3px 3px;background:{GRANAT}"></span>'
            f'<span>{p}</span></li>' for p in s["punkty"]) + '</ul>')
    z = s.get("zdjecie")
    prawa = ""
    if not z:
        # sam tekst: węższa kolumna, żeby wiersze nie były za długie
        return (f'<section id="jak" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px">'
                f'<div style="max-width:860px;margin:0 auto;padding:0 24px"><span style="{NADTYTUL}">{s["nad"]}</span>'
                f'<h2 style="{H2};margin-bottom:22px">{s["h2"]}</h2>{akapity}{punkty}</div></section>')
    if z:
        prawa = (f'<figure style="margin:0"><div style="position:relative;border-radius:30px 30px 30px 110px;overflow:hidden;'
                 f'aspect-ratio:{z.get("proporcje", "4 / 5")};background:{z.get("tlo", "#EEF1F7")}">{obraz(z, "duze", dopasuj=z.get("dopasuj", "cover"))}</div>'
                 + (f'<figcaption style="font:400 13.5px/1.5 Poppins,sans-serif;color:{SZARY};margin-top:12px">{z["podpis"]}</figcaption>' if z.get("podpis") else "")
                 + '</figure>')
    return (f'<section id="jak" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px"><div style="{KONT};'
            f'display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:56px;align-items:center">'
            f'<div><span style="{NADTYTUL}">{s["nad"]}</span><h2 style="{H2};margin-bottom:22px">{s["h2"]}</h2>{akapity}{punkty}</div>'
            f'{prawa}</div></section>')


def sekcja_kroki(d):
    s = d["kroki"]
    karty = "".join(
        f'<div style="border-top:7px solid {GRANAT if i == 0 else "#D9DFEC"};padding:22px 4px 0">'
        f'<div style="font:800 15px/1 Poppins,sans-serif;color:{GRANAT};margin-bottom:12px">{i + 1:02d}</div>'
        f'<h3 style="{H3}">{k["h3"]}</h3><p style="{KARTA_P}">{k["p"]}</p></div>'
        for i, k in enumerate(s["lista"]))
    return (f'<section id="proces" style="padding:82px 0;scroll-margin-top:56px"><div style="{KONT}">'
            f'{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"))}'
            f'<div style="{SIATKA.format(m=240)};gap:34px">{karty}</div></div></section>')


def sekcja_faq(d):
    pyt = "".join(
        '<details class="pdw-faq" style="border-bottom:1px solid #eee;"><summary style="display:flex;justify-content:space-between;'
        'align-items:center;gap:18px;cursor:pointer;list-style:none;padding:22px 2px;font:600 16.5px/1.4 Poppins,sans-serif;'
        f'color:{TEKST}"><span>{p["q"]}</span><span class="pdw-faq-znak" style="flex:0 0 auto;font:400 28px/1 Poppins;'
        f'color:{GRANAT}">+</span></summary><p style="margin:0;padding:0 2px 24px;font:300 15px/1.7 Poppins,sans-serif;'
        f'color:#5A5A60">{p["a"]}</p></details>' for p in d["faq"])
    return (f'<section id="faq" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px">'
            f'<div style="max-width:860px;margin:0 auto;padding:0 24px"><div style="text-align:center;margin-bottom:38px">'
            f'<span style="{NADTYTUL};margin-bottom:12px">FAQ</span><h2 style="{H2};margin:0">Pytania o {d["faq_o"]}</h2></div>'
            f'<div style="background:#fff;border-radius:40px 12px 40px 40px;padding:10px 28px">{pyt}</div></div></section>')


def karta_linku(k, tlo=JASNE):
    zd = ""
    if k.get("zdjecie"):
        z = k["zdjecie"]
        # zdjęcie karty prowadzi tam, gdzie link pod tekstem (bez powiększenia), żeby cała karta była klikalna
        zd = (f'<a href="{k["href"]}" tabindex="-1" aria-hidden="true" style="display:block;position:relative;'
              f'aspect-ratio:16 / 10;overflow:hidden;background:{z.get("tlo", "#EEF1F7")}">'
              f'{obraz(z, dopasuj=z.get("dopasuj", "cover"), zoom=False)}</a>')
    return (f'<div class="pdw-karta" style="background:{tlo};border-radius:36px 10px 36px 36px;overflow:hidden;display:flex;flex-direction:column">'
            f'{zd}<div style="padding:24px 26px 26px;flex:1 1 auto;display:flex;flex-direction:column">'
            f'<h3 style="{H3}">{k["h3"]}</h3><p style="{KARTA_P};margin-bottom:16px">{k["p"]}</p>'
            f'{link_ze_strzalka(k["href"], k["link"])}</div></div>')


def sekcja_powiazane(d):
    if not d.get("powiazane"):
        return ""
    s = d["powiazane"]
    return (f'<section id="zobacz" style="padding:82px 0;scroll-margin-top:56px"><div style="{KONT}">'
            f'{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"))}'
            f'<div style="{SIATKA.format(m=260)}">{"".join(karta_linku(k) for k in s["lista"])}</div></div></section>')


def sekcja_lista_hubu(d):
    s = d["lista"]
    druga = ""
    if d.get("lista2"):
        # druga, mniejsza grupa kart (np. rzadsze materiały): 4 albo 5 w jednym rzędzie na komputerze
        s2 = d["lista2"]
        druga = (f'<div style="margin-top:72px">{naglowek_sekcji(s2["nad"], s2["h2"], s2.get("wstep"))}</div>'
                 f'<div style="{SIATKA.format(m=190 if len(s2["karty"]) == 5 else 230)}">'
                 f'{"".join(karta_linku(k, "#fff") for k in s2["karty"])}</div>')
    return (f'<section id="zdjecia" style="padding:82px 0;background:{JASNE};scroll-margin-top:56px"><div style="{KONT}">'
            f'{naglowek_sekcji(s["nad"], s["h2"], s.get("wstep"))}'
            # 8 kart układa się 4+4, 6 kart 3+3
            f'<div style="{SIATKA.format(m=250 if len(s["karty"]) % 4 == 0 else 290)}">'
            f'{"".join(karta_linku(k, "#fff") for k in s["karty"])}</div>'
            + druga
            + (f'<p style="{WSTEP};margin-top:34px;max-width:760px">{s["dopisek"]}</p>' if s.get("dopisek") else "")
            + '</div></section>')


def sekcja_tekst(d):
    s = d["tekst"]
    akapity = "".join(f'<p style="{AKAPIT}">{p}</p>' for p in s["akapity"])
    return (f'<section id="jak" style="padding:82px 0;scroll-margin-top:56px"><div style="max-width:860px;margin:0 auto;padding:0 24px">'
            f'<span style="{NADTYTUL}">{s["nad"]}</span><h2 style="{H2};margin-bottom:22px">{s["h2"]}</h2>{akapity}</div></section>')


def sekcja_kontakt(d):
    k = d["kontakt"]
    return f'''<section id="kontakt" style="padding:82px 0 92px;scroll-margin-top:56px">
  <div style="max-width:1220px;margin:0 auto 40px;padding:0 24px;text-align:center">
    <h2 style="font:800 clamp(28px,4vw,42px)/1.12 Poppins,sans-serif;margin:0 0 14px;color:{TEKST};letter-spacing:-.01em">{k["h2"]}</h2>
    <p style="font:300 17.5px/1.65 Poppins;color:{SZARY};max-width:620px;margin:0 auto">{k["p"]}</p>
  </div>
  <div style="{KONT};display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:56px;align-items:start">
    <div style="background:{CIEMNY};color:#fff;border-radius:30px 30px 130px;padding:46px 44px">
      <h2 style="font:800 clamp(24px,3vw,30px)/1.15 Poppins,sans-serif;margin:0 0 16px;color:#fff;letter-spacing:-.01em">Skontaktuj się z nami</h2>
      <p style="font:700 16px/1.45 Poppins;margin:0 0 32px;color:#fff">Masz pytania?<br><span style="font-weight:600;color:#C3CCDF">Chętnie pomożemy</span></p>
      <div class="pdw-form">[contact-form-7 id="480"]</div>
    </div>
    <div style="padding-top:6px">
      <img src="https://grawerowanie-laserowe.pl/wp-content/uploads/2024/02/padir-logo.png" alt="Padir" style="height:66px;width:auto;max-width:100%;display:block;margin-bottom:36px" loading="lazy" decoding="async">
      <div style="display:flex;flex-direction:column;gap:22px;margin-bottom:36px">
        <div><div style="font:600 11px/1 Poppins;letter-spacing:.1em;text-transform:uppercase;color:{GRANAT};margin-bottom:6px">Telefon</div><a href="tel:+48227413655" style="font:700 18px/1 Poppins;color:{TEKST};text-decoration:none">+48 22 741 36 55</a></div>
        <div><div style="font:600 11px/1 Poppins;letter-spacing:.1em;text-transform:uppercase;color:{GRANAT};margin-bottom:6px">E-mail</div><a href="mailto:laser@padir.pl" style="font:700 18px/1 Poppins;color:{TEKST};text-decoration:none">laser@padir.pl</a></div>
        <div><div style="font:600 11px/1 Poppins;letter-spacing:.1em;text-transform:uppercase;color:{GRANAT};margin-bottom:6px">Adres</div><span style="font:300 16px/1.4 Poppins;color:{TEKST}">ul. Matuszewska 14, Warszawa</span></div>
      </div>
      <div style="background:{JASNE};border-radius:28px 8px 28px 28px;padding:30px 32px">
        <div style="font:700 14px/1 Poppins;letter-spacing:.06em;text-transform:uppercase;color:{TEKST};margin-bottom:14px">Godziny otwarcia</div>
        <p style="font:300 14.5px/1.7 Poppins;color:#4E4B66;margin:0 0 16px">Poniedziałek-piątek: 8:30-16:00<br>Hala D, wjazd T1</p>
        <p style="font:300 13.5px/1.7 Poppins;color:{SZARY};margin:0">PADIR Ewa Salabura<br>Matuszewska 14, 03-876 Warszawa<br>NIP: 536-104-65-17</p>
      </div>
    </div>
  </div>
</section>'''


def sklej(d):
    arkusz = open(os.path.join(HERE, "arkusz-pdw.html"), encoding="utf-8").read().strip()
    lightbox = open(os.path.join(HERE, "lightbox.html"), encoding="utf-8").read().strip()
    if d.get("hub"):
        srodek = [hero(d), sekcja_lista_hubu(d), sekcja_tekst(d), sekcja_faq(d)]
    else:
        srodek = [hero(d), sekcja_co(d), sekcja_zdjecia(d), sekcja_jak(d), sekcja_kroki(d), sekcja_faq(d),
                  sekcja_powiazane(d)]
    tresc = "\n\n".join([s for s in srodek if s] + [sekcja_kontakt(d)])
    return ('<!-- wp:group {"align":"full","style":{"spacing":{"padding":{"top":"0","bottom":"0","left":"0","right":"0"},'
            '"margin":{"top":"0","bottom":"0"}}},"layout":{"type":"default"}} -->\n'
            '<div class="wp-block-group alignfull" style="margin-top:0;margin-bottom:0;padding:0">\n'
            '<!-- wp:html -->\n<div class="pdw">\n' + arkusz + "\n\n" + nb(tresc) + "\n\n" + lightbox
            + '\n\n</div>\n<!-- /wp:html -->\n</div>\n<!-- /wp:group -->\n')


def wszystkie_klucze():
    return sorted(f[:-5] for f in os.listdir(TRESCI) if f.endswith(".json"))


def wczytaj(klucz):
    return json.load(open(os.path.join(TRESCI, f"{klucz}.json"), encoding="utf-8"))


def adres(d):
    """Adres po publikacji. rodzic: "456" (pod /grawerowanie-laserowe/), "0" (strona główna
    serwisu, np. hub materiałów, który zastąpi treść strony 1212) albo slug huba."""
    if d["rodzic"] == "456":
        return f"{BAZA}/{d['slug']}/"
    if d["rodzic"] == "0":
        return f"/{d['slug']}/"
    return f"{adres(hub_po_slugu(d['rodzic']))}{d['slug']}/"


def sciezka(href):
    """Ścieżka linku wewnętrznego z ukośnikiem na końcu albo None (kotwica, link zewnętrzny)."""
    href = (href or "").replace("https://grawerowanie-laserowe.pl", "")
    if not href.startswith("/"):
        return None
    href = re.split(r"[?#]", href)[0]
    return href if href.endswith("/") else href + "/"


class _Odlinkuj(HTMLParser):
    """Przepisuje fragment HTML bez zmian, tylko zdejmuje <a> wskazane przez niedostepne (tekst zostaje)."""

    def __init__(self, niedostepne):
        super().__init__(convert_charrefs=False)
        self.niedostepne, self.wynik, self.stos, self.zdjete = niedostepne, [], [], 0

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            zdejmij = sciezka(dict(attrs).get("href")) in self.niedostepne
            self.stos.append(zdejmij)
            if zdejmij:
                self.zdjete += 1
                return
        self.wynik.append(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        self.wynik.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if tag == "a" and self.stos and self.stos.pop():
            return
        self.wynik.append(f"</{tag}>")

    def handle_data(self, dane):
        self.wynik.append(dane)

    def handle_entityref(self, nazwa):
        self.wynik.append(f"&{nazwa};")

    def handle_charref(self, nazwa):
        self.wynik.append(f"&#{nazwa};")

    def handle_comment(self, dane):
        self.wynik.append(f"<!--{dane}-->")


def odlinkuj(tekst, niedostepne):
    """(tekst bez linków do niedostepnych ścieżek, liczba zdjętych linków)."""
    def przepisz(zbior):
        p = _Odlinkuj(zbior)
        p.feed(tekst)
        p.close()
        return "".join(p.wynik), p.zdjete
    if przepisz(set())[0] != tekst:
        raise SystemExit(f"nie umiem wiernie przepisać fragmentu: {tekst[:120]}")
    return przepisz(niedostepne)


def do_publikacji(d, opublikowane):
    """Kopia treści do publikacji: bez szarych pól i bez linków do landingów, których jeszcze nie ma.

    opublikowane: ścieżki landingów i hubów opublikowanych albo publikowanych w tej samej partii.
    Zwraca (treść, lista zmian względem szkicu)."""
    d = copy.deepcopy(d)
    niedostepne = {adres(wczytaj(k)) for k in wszystkie_klucze()} - set(opublikowane)
    zmiany = []
    if any("miejsce" in z for z in d["hero"]["zdjecia"]):
        raise SystemExit(f"{d['slug']}: szare pole w nagłówku, strony nie da się opublikować bez zdjęcia")
    for grupa in ("lista", "lista2"):
        for k in (d.get(grupa) or {}).get("karty", []):
            if sciezka(k["href"]) in niedostepne:
                raise SystemExit(f"{d['slug']}: karta „{k['h3']}” prowadzi do nieopublikowanej strony {k['href']}")
            if "miejsce" in (k.get("zdjecie") or {}):
                raise SystemExit(f"{d['slug']}: karta „{k['h3']}” ma szare pole zamiast zdjęcia")
    if d.get("zdjecia"):
        lista = [z for z in d["zdjecia"]["lista"] if "miejsce" not in z]
        if len(lista) < len(d["zdjecia"]["lista"]):
            zmiany.append(f"galeria bez {len(d['zdjecia']['lista']) - len(lista)} szarych pól")
        if lista:
            d["zdjecia"]["lista"] = lista
        else:
            del d["zdjecia"]
            zmiany.append("bez galerii (same szare pola)")
    if d.get("powiazane"):
        lista = [k for k in d["powiazane"]["lista"] if sciezka(k["href"]) not in niedostepne]
        zmiany += [f"bez karty „{k['h3']}” ({k['href']} jeszcze nieopublikowana)"
                   for k in d["powiazane"]["lista"] if k not in lista]
        if lista:
            d["powiazane"]["lista"] = lista
        else:
            del d["powiazane"]

    def przejdz(x):
        if isinstance(x, dict):
            return {kk: przejdz(v) for kk, v in x.items()}
        if isinstance(x, list):
            return [przejdz(v) for v in x]
        if isinstance(x, str) and "<a " in x:
            nowy, ile = odlinkuj(x, niedostepne)
            if ile:
                zmiany.append(f"bez linku w zdaniu „{widoczny_tekst(x)[:70]}…”")
            return nowy
        return x
    return przejdz(d), zmiany


def zbuduj_publikacje(klucze, opublikowane):
    """Składa <klucz>/publikacja.html (wersja do publikacji) i zwraca {klucz: (html, zmiany)}."""
    wynik = {}
    for k in klucze:
        d, zmiany = do_publikacji(wczytaj(k), opublikowane)
        t = sklej(d)
        open(os.path.join(HERE, k, "publikacja.html"), "w", encoding="utf-8").write(t)
        wynik[k] = (t, zmiany)
    return wynik


def widoczny_tekst(t):
    t = re.sub(r"<(style|script)\b.*?</\1>|<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def akapity_tresci(d):
    """Widoczne teksty z JSON-a: treść, podpisy zdjęć, karty z linkami, kontakt i opis Yoast."""
    out = [d["hero"]["lead"], d["hero"]["opis"], (d.get("yoast") or {}).get("metadesc", "")]
    out += [z.get("podpis", "") for z in d["hero"].get("zdjecia", [])]
    out += [z.get("podpis", "") for z in (d.get("zdjecia") or {}).get("lista", [])]
    out += [k.get("p", "") for k in (d.get("powiazane") or {}).get("lista", [])]
    out += [(d.get("kontakt") or {}).get("p", "")]
    for sek in ("co", "jak", "tekst"):
        s = d.get(sek) or {}
        out += [s.get("wstep", "")] + s.get("akapity", []) + s.get("punkty", [])
        out += [k["p"] for k in s.get("karty", [])]
    out += [k["p"] for k in (d.get("kroki") or {}).get("lista", [])]
    out += [p["a"] for p in d.get("faq", [])]
    if d.get("hub"):
        out += [k["p"] for k in d["lista"]["karty"] + (d.get("lista2") or {}).get("karty", [])]
    return [widoczny_tekst(x) for x in out if x]


def podobienstwo(klucze):
    """Akapity, które powtarzają 7 słów z rzędu z opublikowanej strony (korpus) albo z innego landingu.

    Porównujemy akapit z akapitem, więc ciągi na styku dwóch sekcji się nie liczą."""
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
        print("  (brak PADIR_KORPUS z tekstami opublikowanych stron, porównuję tylko landingi między sobą)")
    landingi = {k: akapity_tresci(wczytaj(k)) for k in wszystkie_klucze()}
    for k, akap in landingi.items():
        for a in akap:
            for g in gramy(a):
                zrodla.setdefault(g, "landing " + k)
    zgloszen = 0
    for k in klucze:
        for a in landingi[k]:
            kolizje = {zrodla[g] for g in gramy(a) if zrodla.get(g) not in (None, "landing " + k)}
            if kolizje:
                zgloszen += 1
                print(f"  {k}: „{a[:90]}…” powtarza: {', '.join(sorted(kolizje))}")
    print(f"  podobieństwo: {zgloszen} akapitów z powtórzonym ciągiem 7 słów")


def uzyte_zdjecia(d):
    ids = set()

    def szukaj(x):
        if isinstance(x, dict):
            if "id" in x and "alt" in x:
                ids.add(str(x["id"]))
            for v in x.values():
                szukaj(v)
        elif isinstance(x, list):
            for v in x:
                szukaj(v)
    szukaj(d)
    return ids


def dociagnij_media(klucze):
    """Dopisuje do media.json zdjęcia, których tam jeszcze nie ma (adresy i rozmiary z API)."""
    brak = set()
    for k in klucze:
        brak |= uzyte_zdjecia(wczytaj(k)) - set(media())
    if not brak:
        return
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))  # wordpress/, tu leży wp.py
    from wp import call
    st, r = call("GET", f"/wp/v2/media?include={','.join(sorted(brak))}&per_page=100"
                        f"&_fields=id,source_url,media_details,alt_text")
    for m in r:
        d = m["media_details"]
        s = d.get("sizes", {})

        def wybierz(*k):
            return next(({"url": s[x]["source_url"], "w": s[x]["width"], "h": s[x]["height"]}
                         for x in k if x in s), None)
        media()[str(m["id"])] = {"plik": m["source_url"], "w": d.get("width"), "h": d.get("height"),
                                 "alt": m.get("alt_text", ""), "srednie": wybierz("medium_large", "large"),
                                 "duze": wybierz("large", "1536x1536")}
    json.dump(media(), open(os.path.join(HERE, "media.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"media.json: dopisane {sorted(str(m['id']) for m in r)}")


def main():
    klucze = [a for a in sys.argv[1:] if not a.startswith("--")] or wszystkie_klucze()
    if "--media" in sys.argv:
        dociagnij_media(klucze)
    wyniki = {}
    for k in klucze:
        d = wczytaj(k)
        t = sklej(d)
        os.makedirs(os.path.join(HERE, k), exist_ok=True)
        open(os.path.join(HERE, k, "strona.html"), "w", encoding="utf-8").write(t)
        wyniki[k] = t
        slow = len(widoczny_tekst(t).split())
        print(f"{k:<28} {adres(d):<62} {slow:>5} słów, {len(re.findall('<img', t)) - 2:>2} zdjęć, "
              f"{t.count('ramka miejsce')} miejsc na zdjęcia")
    if "--podobienstwo" in sys.argv:
        podobienstwo(klucze)


if __name__ == "__main__":
    main()
