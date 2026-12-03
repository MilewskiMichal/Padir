# Zgody producentów na zdjęcia maszyn (strona „Park maszyn”)

Stan: 03.12.2026. Żaden z trzech producentów nie udostępnia zdjęć do swobodnego użytku. Bez zgody zdjęć nie wgrywamy: `media_wgraj.py` pomija wpisy bez `"zgoda": true` w `producenci.json`.

| producent | co mówi regulamin | gdzie |
|---|---|---|
| Trotec Laser | „Kopiowanie, modyfikacja lub wykorzystanie tych treści w jakiejkolwiek formie jest zabronione bez uprzedniej zgody firmy Trotec Laser GmbH.” Strefy prasowej ze zdjęciami nie ma. | https://www.troteclaser.com/pl/terms-of-use |
| Kimla | Do pobrania jest tylko logotyp (dla partnerów i kontrahentów). „W sprawach innych materiałów reklamowych prosimy skontaktować się mailowo” (adres na stronie /logotyp). Stopka: „Wszelkie prawa zastrzeżone”. | https://www.kimla.pl/logotyp |
| Polska Grupa CNC (PGCNC) | Regulamin sklepu, § 13: zdjęcia „udostępnione jedynie na użytek Sklepu”, na inne użycie „Klient obowiązany jest uzyskać pisemną zgodę Sprzedawcy”. | https://pgcnc.pl/regulamin-sklepu |

Padir jest klientem każdej z tych firm, więc zgoda zwykle jest formalnością. Najprościej poprosić od razu o zdjęcia prasowe w pełnej rozdzielczości (Kimla ma na stronie tylko 1386 px, a Trotec nie ma czystego zdjęcia Q500).

Po zgodzie: w `producenci.json` ustawić `"zgoda": true` i `"zgoda_od": "<kto i kiedy>"`, uruchomić `media_wgraj.py` (na sucho, potem `--wdroz`), potem `zbuduj.py` i `../szkic_wdroz.py park-maszyn --wdroz`.

## Mail do Trotec (lasery@troteclaser.com)

Temat: Zgoda na użycie zdjęć maszyn Trotec na stronie Padir

Dzień dobry,

piszę w imieniu pracowni Padir z Warszawy (grawerowanie-laserowe.pl). Pracujemy na laserach Trotec: SP2000, SP500, Q500, Speedy 360 i Speedy 300.

Przygotowujemy na naszej stronie podstronę o parku maszyn i chcielibyśmy przy każdym laserze pokazać jego zdjęcie produktowe, podpisane jako zdjęcie producenta, obok zdjęcia tej maszyny w naszej hali. Chodzi o zdjęcia ze strony troteclaser.com, np. render SP2000 (laser-cutting-machine-sp2000-left-15.png).

Czy możemy prosić o zgodę na takie użycie? Jeśli macie Państwo zdjęcia prasowe tych modeli, chętnie je od Państwa weźmiemy. Przyda się zwłaszcza zdjęcie samego Q500, bo na stronie jest tylko wersja z osobą przy maszynie.

Pozdrawiam
[podpis]

## Mail do Kimla (kimla@kimla.pl, do wiadomości kontakt do materiałów reklamowych ze strony /logotyp)

Temat: Zgoda na użycie zdjęcia plotera BPF 2131 na stronie Padir

Dzień dobry,

piszę w imieniu pracowni Padir z Warszawy (grawerowanie-laserowe.pl). Pracujemy na ploterze frezującym Kimla BPF 2131.

Przygotowujemy na naszej stronie podstronę o parku maszyn i chcielibyśmy pokazać przy tej maszynie jej zdjęcie produktowe z Państwa strony (plik 89-bpf2131.jpg z sekcji „Przykładowe konfiguracje”), podpisane jako zdjęcie producenta, obok zdjęcia maszyny w naszej hali.

Czy możemy prosić o zgodę na takie użycie? Jeśli to możliwe, prosimy też o to zdjęcie w większej rozdzielczości albo o inne zdjęcie prasowe BPF 2131.

Pozdrawiam
[podpis]

## Mail do Polskiej Grupy CNC (biuro@pgcnc.pl)

Temat: Zgoda na użycie zdjęcia plotera 1525 ATC na stronie Padir

Dzień dobry,

piszę w imieniu pracowni Padir z Warszawy (grawerowanie-laserowe.pl). Pracujemy na Państwa ploterze frezującym 1525 ATC.

Przygotowujemy na naszej stronie podstronę o parku maszyn i chcielibyśmy pokazać przy tej maszynie zdjęcie produktowe z karty plotera 1525 ATC w Państwa sklepie (zdjęcie z przodu na białym tle), podpisane jako zdjęcie producenta, obok zdjęcia maszyny w naszej hali.

Regulamin sklepu wymaga na to pisemnej zgody, dlatego o nią prosimy. Jeśli macie Państwo inne zdjęcia prasowe tego modelu, chętnie je wykorzystamy.

Pozdrawiam
[podpis]
