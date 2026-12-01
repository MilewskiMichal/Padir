# Landingi przedmiotów i materiałów

Proste strony pod zapytania o konkretny przedmiot albo materiał. Szkice od 01.12.2026, czekają na akceptację.

- **Przedmioty** wiszą pod /grawerowanie-laserowe/ (456): hub 2652 i 6 landingów.
- **Materiały** wiszą pod istniejącą stroną /materialy-do-grawerowania/ (1212). Ta strona zostaje hubem materiałów: adres, tytuł i pola Yoast się nie zmieniają, dostaje nową treść w układzie `.pdw` z kartami prowadzącymi do 10 landingów. Nową treść 1212 można obejrzeć w szkicu 2651 (slug `materialy-do-grawerowania-szkic`, bez rodzica). Dzięki temu nie ma dwóch stron z listą materiałów.

| klucz | id | adres po publikacji |
|---|---|---|
| przedmioty (hub) | 2652 | /grawerowanie-laserowe/przedmioty/ |
| kieliszki | 2654 | …/przedmioty/grawerowane-kieliszki/ |
| noze | 2659 | …/przedmioty/grawerowane-noze/ |
| tabliczki | 2664 | …/przedmioty/grawerowane-tabliczki-znamionowe/ |
| kubki | 2656 | …/przedmioty/grawerowane-kubki-i-butelki-termiczne/ |
| pendrive | 2660 | …/przedmioty/grawerowane-pendrive-i-powerbanki/ |
| kody-qr | 2655 | …/przedmioty/grawerowane-kody-qr-i-data-matrix/ |
| materialy (hub) | 1212, szkic treści 2651 | /materialy-do-grawerowania/ |
| szklo | 2663 | /materialy-do-grawerowania/grawerowanie-szkla/ |
| metal | 2658 | …/grawerowanie-metalu/ |
| drewno | 2653 | …/grawerowanie-drewna/ |
| plexi | 2661 | …/grawerowanie-plexi-i-tworzyw/ |
| laminat | 2657 | …/grawerowanie-laminatu/ |
| skora | 2662 | …/grawerowanie-skory/ |
| filc | 2682 | …/grawerowanie-filcu-i-tkanin/ |
| papier | 2691 | …/grawerowanie-papieru-i-kartonu/ |
| kamien | 2683 | …/grawerowanie-kamienia/ |
| owoce | 2690 | …/grawerowanie-owocow/ |

Prezenty zostają na /grawerowanie-laserowe/prezenty/ (1812); hub przedmiotów do nich linkuje.

## Pliki

- `tresci/<klucz>.json`: cała treść strony, zdjęcia (id z biblioteki mediów) i pola Yoast. Tu się poprawia tekst.
  - Hub ma `"hub": true` i listę kart w `lista` (oraz drugą grupę w `lista2`).
  - Hub materiałów ma też `"strona": 1212` (strona, na którą trafi treść) i `szkic_slug`.
- `zbuduj.py`: składa `<klucz>/strona.html` w układzie `.pdw` strony 456 (arkusze `arkusz-pdw.html`, powiększanie zdjęć `lightbox.html`, formularz 480).
  - `--media` dociąga z API brakujące zdjęcia do `media.json`.
  - `--podobienstwo` szuka tekstów, które powtarzają 7 słów z rzędu z opublikowanej strony albo z innego landingu: akapitów, kart, podpisów zdjęć, kontaktu i opisu Yoast. Teksty opublikowanych stron wskazuje zmienna `PADIR_KORPUS`.
  - W kartach hubów zdjęcie jest linkiem do landingu (bez powiększenia), więc klika się cała karta, nie tylko link pod tekstem.
- `landingi_wdroz.py`: zapisuje szkice (najpierw huby, potem landingi z rodzicem), z próbą na sucho, kopią do `backup/` (poza gitem) i kontrolą po zapisie. Identyfikatory w `strony-id.json`.
  - Landingi materiałów dostają rodzica 1212, a szkic huba materiałów nie ma rodzica.
  - Skrypt zmienia tylko szkice; opublikowanej strony 1212 nie dotyka.
- `../../materialy/materialy_publikacja.py`: przenosi treść `materialy/strona.html` na opublikowaną stronę 1212 (treść i szablon `page-no-title`, z kopią i kontrolą).
- `../../grawerowanie/przedmioty_materialy_linki.py`: zmiana na 456 (karta „Kody QR i Data Matrix”, linki z kart przedmiotów i materiałów, link do huba przedmiotów).
- `przekierowanie_noze.py`: 301 ze starej strony noży (2228) na landing noży i przełączenie 2228 na szkic.

Szare pola `ramka miejsce` to brakujące zdjęcia (powerbank, kod z realizacji, seria kubków, laminat, skóra, filc, papier, kamień, owoce). Sprawdzarka puszcza je tylko z `--szkic`.

## Skąd fakty

Tylko z opublikowanych stron:

- 456: materiały, lasery CO₂ i fiber, głowica obrotowa, przyrząd przy serii, próbka, pliki AI/EPS/SVG/PDF/CDR, 100 zł minimum, 2 dni albo od ręki za dopłatą, filc, tkaniny, papier, karton i owoce.
- Wpis 2648: Data Matrix i QR, zachowanie metalu, aluminium, tworzyw, drewna i laminatu.
- 2264 i 2283: zastosowania tabliczek, laminatu i filcu.
- 8 i wpis 2545: filc, tkaniny, papier i karton.
- 2470: tkanina na elewację Zamku Sułkowskich.
- Obecna treść 1212: kamień i owoce (to jedyne źródło dla kamienia, patrz pytania do klienta).
- Galeria 1397: podpisy zdjęć.

Obietnic ze stron 2264 i 2283 bez potwierdzenia nie przenosiliśmy (raport czytelności kodów, test 50 cykli zmywarki, próg 12 sztuk). Treść 18 stron przeszła weryfikację faktów i języka (workflow 01.12); pytania, które z niej wyszły, są w `PYTANIA-DO-KLIENTA.md`.

## Przy publikacji

Kolejność ma znaczenie, bo sprawdzarka w trybie produkcyjnym nie przepuści linku do szkicu.

1. Akceptacja klienta i odpowiedzi z `PYTANIA-DO-KLIENTA.md` (sekcja o landingach); zdjęcia w miejsce szarych pól albo usunięcie pustych galerii.
2. Usunąć z tytułów dopisek „(szkic do akceptacji)”.
3. Pola Yoast (tytuł, opis, fraza) są w `tresci/*.json`, ale REST API nie przyjmuje ich dla stron (dla wpisów tak). Wpisać w panelu albo rozszerzyć na strony fragment kodu, który rejestruje te pola dla wpisów. Strona 1212 ma już swoje pola Yoast; zostają.
4. Opublikować 10 landingów materiałów (dzieci 1212), odświeżyć `narzedzia/odswiez_zrodla.py`.
5. `python3 ../../materialy/materialy_publikacja.py` na sucho, potem `--wdroz`. Sprawdzić serwowaną /materialy-do-grawerowania/?odswiez=1, potem szkic 2651 do kosza.
6. Opublikować hub przedmiotów 2652, potem 6 landingów przedmiotów, znów `odswiez_zrodla.py`, każdą stronę sprawdzić bez `--szkic`.
7. `przedmioty_materialy_linki.py` (najpierw na sucho).
8. `przekierowanie_noze.py` (najpierw na sucho).
