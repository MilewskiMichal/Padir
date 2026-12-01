#!/usr/bin/env python3
"""Strona 456 (/grawerowanie-laserowe/): linki do landingów przedmiotów i materiałów.

Uruchamiać DOPIERO po publikacji landingów (pages/szkice/landingi/). Wcześniej
sprawdzarka bez --szkic zatrzyma zapis, bo linki prowadziłyby do szkiców.

Co zmienia, tylko w dwóch sekcjach:
  „Najczęściej grawerowane przedmioty”
    - nowa, siódma karta „Kody QR i Data Matrix” na końcu siatki,
    - siatka 4 karty w rzędzie zamiast 3 (7 kart układa się 4+3, a nie 3+3+1),
    - link z każdej karty do jej landingu; Noże i Tabliczki zmieniają adres
      (stara strona noża i wpis o tabliczkach zostają podlinkowane z landingów),
      Prezenty zostają bez zmian (/grawerowanie-laserowe/prezenty/),
    - zdanie pod siatką dostaje link do hubu /grawerowanie-laserowe/przedmioty/.
  „Na czym grawerujemy” (#materialy)
    - link z każdej z sześciu kart do landingu materiału (/materialy-do-grawerowania/<slug>/),
    - w zdaniu pod kartami linki do filcu i tkanin, papieru i kartonu oraz owoców;
      link „pełną listę materiałów” do /materialy-do-grawerowania/ (1212) już tam jest.

Kolejność publikacji: landingi materiałów, nowa treść 1212
(pages/materialy/materialy_publikacja.py), landingi przedmiotów, na końcu ten skrypt.

    python3 przedmioty_materialy_linki.py            # próba na sucho
    python3 przedmioty_materialy_linki.py --wdroz
"""
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WORDPRESS = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, WORDPRESS)
from wp import call  # noqa: E402

STRONA = 456
KOPIA = os.path.join(HERE, "backup-456-przed-linkami-do-landingow.json")
SPRAWDZARKA = os.path.join(WORDPRESS, "narzedzia", "sprawdz_szkic.py")
P, M = "/grawerowanie-laserowe/przedmioty/", "/materialy-do-grawerowania/"

# tytuł karty -> (adres landingu, tekst linku); None = karta bez zmian
PRZEDMIOTY = {
    "Kieliszki": (P + "grawerowane-kieliszki/", "Grawerowane kieliszki"),
    "Prezenty": None,
    "Noże": (P + "grawerowane-noze/", "Noże z grawerem"),
    "Powerbanki i pendrive'y": (P + "grawerowane-pendrive-i-powerbanki/", "Pendrive'y z grawerem"),
    "Kubki i butelki termiczne": (P + "grawerowane-kubki-i-butelki-termiczne/", "Kubki z grawerem"),
    "Tabliczki znamionowe": (P + "grawerowane-tabliczki-znamionowe/", "Więcej o tabliczkach"),
}
MATERIALY = {
    "Szkło": (M + "grawerowanie-szkla/", "Grawerowanie szkła"),
    "Stal, aluminium, mosiądz": (M + "grawerowanie-metalu/", "Grawerowanie metalu"),
    "Drewno i sklejka": (M + "grawerowanie-drewna/", "Grawerowanie drewna"),
    "Tworzywa i plexi": (M + "grawerowanie-plexi-i-tworzyw/", "Grawerowanie plexi"),
    "Laminat grawerski": (M + "grawerowanie-laminatu/", "Grawerowanie laminatu"),
    "Skóra": (M + "grawerowanie-skory/", "Grawerowanie skóry"),
}
QR = P + "grawerowane-kody-qr-i-data-matrix/"
QR_ZDJECIE = ("https://grawerowanie-laserowe.pl/wp-content/uploads/2026/11/"
              "padir-infografika-data-matrix-czy-qr-768x1567.png")

STRZALKA = ('<svg viewBox="0 0 36 40" width="16" height="18" fill="none" stroke="#12388C" stroke-width="6" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display: inline-block; '
            'vertical-align: -3px; margin-left: 6px;"><polyline points="6,6 20,20 6,34"></polyline>'
            '<polyline points="18,6 32,20 18,34"></polyline></svg>')


def link(href, tekst):
    """Ten sam zapis co istniejące linki kart na 456 (Prezenty, Noże)."""
    przed, ost = tekst.rsplit(" ", 1)
    return (f'<a href="{href}" style="display: inline-block; align-self: flex-start; margin-top: auto; '
            f'font: 800 15px / 1.4 Poppins, sans-serif; color: rgb(18, 56, 140); text-decoration: none;">'
            f'{przed} <span style="white-space: nowrap;">{ost}{STRZALKA}</span></a>')


KARTA_QR = f'''        <div style="background: rgb(245, 245, 245); border-radius: 36px 10px 36px 36px; overflow: hidden; display: flex; flex-direction: column;">
          <div style="aspect-ratio: 16 / 10; overflow: hidden; background: rgb(255, 255, 255);"><img src="{QR_ZDJECIE}" alt="Kod Data Matrix i kod QR obok siebie na grafice porównawczej" style="width: 100%; height: 100%; object-fit: cover; object-position: 50% 25%; display: block;" loading="lazy" decoding="async" data-pdw-zoom></div>
          <div style="padding: 24px 26px 26px; flex: 1 1 auto; display: flex; flex-direction: column;">
            <h3 style="font: 700 18px / 1.3 Poppins, sans-serif; margin: 0px 0px 6px; color: rgb(20, 20, 20) !important;">Kody QR i Data Matrix</h3>
            <p style="font: 300 14px / 1.6 Poppins; color: rgb(107, 107, 107); margin: 0px 0px 14px;">Kody i numery seryjne na częściach, obudowach i tabliczkach, czytelne dla telefonu albo skanera.</p>
            {link(QR, "Kody QR i Data Matrix")}
          </div>
        </div>
'''


def zmien_karte(blok, tytul, cel):
    """Ustawia link karty (dodaje albo podmienia) i margines akapitu pod linkiem."""
    wz = re.compile(r'(<h3[^>]*>' + re.escape(tytul) + r'</h3>\s*<p style="[^"]*?margin: )([^;"]*)(;?"[^>]*>.*?</p>)'
                    r'(\s*<a href="[^"]*"[^>]*>.*?</a>)?', re.S)
    ile = len(wz.findall(blok))
    if ile != 1:
        sys.exit(f"PRZERYWAM: karta „{tytul}” występuje {ile} razy")
    return wz.sub(lambda m: m.group(1) + "0px 0px 14px" + m.group(3) + "\n            " + link(*cel), blok)


def wytnij(c, start, koniec):
    a = c.find(start)
    b = c.find(koniec, a)
    if a < 0 or b < 0 or c.count(start) != 1:
        sys.exit(f"PRZERYWAM: nie znalazłem jednoznacznie fragmentu „{start[:50]}”")
    return a, b


def zmien(c):
    # 1. Przedmioty
    a, b = wytnij(c, ">Najczęściej grawerowane przedmioty</h2>", "</section>")
    blok = c[a:b]
    for tytul, cel in PRZEDMIOTY.items():
        if cel:
            blok = zmien_karte(blok, tytul, cel)
    siatka = 'grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr));'
    if blok.count(siatka) != 1:
        sys.exit("PRZERYWAM: nie znalazłem siatki kart przedmiotów")
    blok = blok.replace(siatka, 'grid-template-columns: repeat(auto-fill, minmax(min(100%, 260px), 1fr));')
    zdanie = "…i wiele, wiele innych: obrączki, zegarki, etui, laptopy, a nawet owoce."
    koniec_siatki = '    </div>\n    <p style="font: 300 17px / 1.65 Poppins, sans-serif; color: rgb(107, 107, 107); margin: 34px 0px 0px;">' + zdanie
    if blok.count(koniec_siatki) != 1:
        sys.exit("PRZERYWAM: nie znalazłem końca siatki przedmiotów")
    blok = blok.replace(koniec_siatki, KARTA_QR + koniec_siatki)
    blok = blok.replace(zdanie, zdanie + f' Opisy i zdjęcia zebraliśmy w dziale <a href="{P}">grawerowane przedmioty</a>.')
    c = c[:a] + blok + c[b:]

    # 2. Materiały
    a, b = wytnij(c, 'id="materialy"', "</section>")
    blok = c[a:b]
    for tytul, cel in MATERIALY.items():
        blok = zmien_karte(blok, tytul, cel)
    stare = "Grawerujemy też filc, tkaniny, papier i karton, a nawet skórkę owoców."
    if blok.count(stare) != 1:
        sys.exit("PRZERYWAM: nie znalazłem zdania pod kartami materiałów")
    blok = blok.replace(stare, f'Grawerujemy też <a href="{M}grawerowanie-filcu-i-tkanin/">filc, tkaniny</a>, '
                               f'<a href="{M}grawerowanie-papieru-i-kartonu/">papier i karton</a>, a nawet '
                               f'<a href="{M}grawerowanie-owocow/">skórkę owoców</a>.')
    return c[:a] + blok + c[b:]


def kontrola(stara, nowa):
    z = []
    if nowa.count(">Kody QR i Data Matrix</h3>") != 1:
        z.append("karta QR nie występuje dokładnie raz")
    inne = [M + s + "/" for s in ("grawerowanie-filcu-i-tkanin", "grawerowanie-papieru-i-kartonu", "grawerowanie-owocow")]
    for cel in [QR] + [v[0] for v in PRZEDMIOTY.values() if v] + [v[0] for v in MATERIALY.values()] + inne:
        if f'href="{cel}"' not in nowa:
            z.append(f"brak linku {cel}")
    if "/grawerowanie-laserowe/grawerowanie-na-nozu/" in nowa:
        z.append("został link do starej strony noża")
    for otw, zam in (("<div", "</div>"), ("<a ", "</a>"), ("<section", "</section>")):
        if nowa.count(otw) - stara.count(otw) != nowa.count(zam) - stara.count(zam):
            z.append(f"{otw}: liczba otwarć i zamknięć zmieniła się nierówno")
    for znak in ("—", "–"):
        if znak in nowa:
            z.append(f"pauza {znak!r} w treści")
    return z


def main(na_sucho=True):
    st, p = call("GET", f"/wp/v2/pages/{STRONA}?context=edit&_fields=id,link,content,status")
    stara = p["content"]["raw"]
    nowa = zmien(stara)
    print(f"strona {STRONA} ({p['status']}): {len(stara)} -> {len(nowa)} znaków")
    print(f"  kart przedmiotów: 6 -> 7 (Kody QR i Data Matrix), linków do landingów: "
          f"{sum(1 for v in PRZEDMIOTY.values() if v) + 1} przedmiotów + {len(MATERIALY) + 3} materiałów + hub przedmiotów")
    z = kontrola(stara, nowa)
    for x in z:
        print("  ✗", x)
    if z:
        sys.exit("PRZERYWAM.")
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(nowa)
    flagi = ["--szkic"] if na_sucho else []
    w = subprocess.run([sys.executable, "-I", SPRAWDZARKA, f.name, "--json"] + flagi, capture_output=True, text=True)
    os.unlink(f.name)
    wynik = json.loads(w.stdout)
    print(f"  sprawdzarka{' (--szkic, landingi to jeszcze szkice)' if na_sucho else ''}: "
          f"{len(wynik['bledy'])} błędów, {len(wynik['ostrzezenia'])} ostrzeżeń")
    for b in wynik["bledy"]:
        print("    ✗", b["opis"][:150])
    if wynik["bledy"]:
        sys.exit("PRZERYWAM: sprawdzarka zgłasza błędy (czy landingi są już opublikowane?)")
    if na_sucho:
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    json.dump({"id": STRONA, "content": stara}, open(KOPIA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"  kopia: {os.path.basename(KOPIA)}")
    st2, r = call("POST", f"/wp/v2/pages/{STRONA}", body={"content": nowa})
    print(f"zapis: HTTP {st2}")
    if st2 != 200:
        print(json.dumps(r, ensure_ascii=False)[:400])
        sys.exit(1)
    st3, po = call("GET", f"/wp/v2/pages/{STRONA}?context=edit&_fields=content,status")
    print(f"  status: {po['status']}, treść zgodna z wysłaną: {po['content']['raw'] == nowa}")
    print(f"  sprawdź serwowaną stronę: {p['link']}?odswiez=1")


if __name__ == "__main__":
    main(na_sucho="--wdroz" not in sys.argv)
