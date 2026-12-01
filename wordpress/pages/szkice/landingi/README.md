# Landingi przedmiotów i materiałów

Proste strony pod zapytania o konkretny przedmiot albo materiał, pod /grawerowanie-laserowe/ (456). Szkice od 01.12.2026, czekają na akceptację.

| klucz | id | adres po publikacji |
|---|---|---|
| przedmioty (hub) | 2652 | /grawerowanie-laserowe/przedmioty/ |
| kieliszki | 2654 | …/przedmioty/grawerowane-kieliszki/ |
| noze | 2659 | …/przedmioty/grawerowane-noze/ |
| tabliczki | 2664 | …/przedmioty/grawerowane-tabliczki-znamionowe/ |
| kubki | 2656 | …/przedmioty/grawerowane-kubki-i-butelki-termiczne/ |
| pendrive | 2660 | …/przedmioty/grawerowane-pendrive-i-powerbanki/ |
| kody-qr | 2655 | …/przedmioty/grawerowane-kody-qr-i-data-matrix/ |
| materialy (hub) | 2651 | /grawerowanie-laserowe/materialy/ |
| szklo | 2663 | …/materialy/grawerowanie-szkla/ |
| metal | 2658 | …/materialy/grawerowanie-metalu/ |
| drewno | 2653 | …/materialy/grawerowanie-drewna/ |
| plexi | 2661 | …/materialy/grawerowanie-plexi-i-tworzyw/ |
| laminat | 2657 | …/materialy/grawerowanie-laminatu/ |
| skora | 2662 | …/materialy/grawerowanie-skory/ |

Prezenty zostają na /grawerowanie-laserowe/prezenty/ (1812); hub przedmiotów do nich linkuje.

## Pliki

- `tresci/<klucz>.json`: cała treść strony, zdjęcia (id z biblioteki mediów) i pola Yoast. Tu się poprawia tekst.
- `zbuduj.py`: składa `<klucz>/strona.html` w układzie `.pdw` strony 456 (arkusze `arkusz-pdw.html`, powiększanie zdjęć `lightbox.html`, formularz 480). `--media` dociąga z API brakujące zdjęcia do `media.json`, `--podobienstwo` szuka akapitów, które powtarzają 7 słów z rzędu z opublikowanej strony albo z innego landingu (teksty opublikowanych stron wskazuje zmienna `PADIR_KORPUS`).
- `landingi_wdroz.py`: zapisuje szkice (najpierw huby, potem landingi z rodzicem-hubem), z próbą na sucho, kopią do `backup/` (poza gitem) i kontrolą po zapisie. Identyfikatory w `strony-id.json`.
- `../../grawerowanie/przedmioty_materialy_linki.py`: zmiana na 456 (karta „Kody QR i Data Matrix”, linki z kart przedmiotów i materiałów, linki do hubów). Uruchamiać dopiero po publikacji landingów.

Szare pola `ramka miejsce` to brakujące zdjęcia (powerbank, kod z realizacji, seria kubków, laminat, skóra). Sprawdzarka puszcza je tylko z `--szkic`.

## Skąd fakty

Tylko z opublikowanych stron: 456 (materiały, lasery CO₂ i fiber, głowica obrotowa, przyrząd przy serii, próbka, pliki AI/EPS/SVG/PDF/CDR, 100 zł minimum, 2 dni albo od ręki za dopłatą), wpis 2648 (Data Matrix i QR, zachowanie metalu, aluminium, tworzyw, drewna i laminatu), 2264 i 2283 (zastosowania tabliczek i laminatu), galeria 1397 (podpisy zdjęć). Obietnic ze stron 2264 i 2283 bez potwierdzenia nie przenosiliśmy (raport czytelności kodów, test 50 cykli zmywarki, próg 12 sztuk).

## Przy publikacji

1. Akceptacja klienta i odpowiedzi z `PYTANIA-DO-KLIENTA.md` (sekcja o landingach); zdjęcia w miejsce szarych pól.
2. Usunąć z tytułów dopisek „(szkic do akceptacji)”.
3. Pola Yoast (tytuł, opis, fraza) są w `tresci/*.json`, ale REST API nie przyjmuje ich dla stron (dla wpisów tak). Wpisać w panelu albo rozszerzyć na strony fragment kodu, który rejestruje te pola dla wpisów.
4. Opublikować najpierw huby, potem landingi, odświeżyć `narzedzia/odswiez_zrodla.py`, sprawdzić każdą stronę bez `--szkic`.
5. Uruchomić `przedmioty_materialy_linki.py` (najpierw na sucho).
6. Przekierowanie 301 ze starej strony noży /grawerowanie-laserowe/grawerowanie-na-nozu/ (2228) na nowy landing, przez API wtyczki Przekierowanie (`/redirection/v1/redirect`), i decyzja co do /materialy-do-grawerowania/ (1212).
