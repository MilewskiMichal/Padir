# Pytania do klienta ze szkiców

Żółte ramki zniknęły ze szkiców 13.10 (decyzja zleceniodawcy). Pytania zostają tutaj jako notatka do rozmowy z klientem: strony już ich nie pokazują, a treść bez potwierdzenia po prostu na nich nie stoi.

Podgląd szkiców (po zalogowaniu do panelu WordPressa):

- Grawerowanie laserowe: https://grawerowanie-laserowe.pl/?page_id=2584&preview=true
- Frezowanie CNC: https://grawerowanie-laserowe.pl/?page_id=2585&preview=true
- Usługi dla marketingu: https://grawerowanie-laserowe.pl/?page_id=2602&preview=true

## Już ustalone

- 13.10: Grawerowanie, FAQ. Szkło bez progu 12 sztuk. Grawer w ciągu 2 dni albo od ręki za dodatkową opłatą. Najniższa cena za realizację to 100 zł.
- 13.10: Żółte ramki usunięte z obu szkiców.
- 13.10: Grawerowanie, sekcja „Zastosowania” w dwóch częściach: „Branże, w których grawerujemy” (przemysł, HoReCa, marketing) i „Najczęściej grawerowane przedmioty” (kieliszki, prezenty, noże, powerbanki i pendrive'y, kubki i butelki termiczne, tabliczki znamionowe) z przyciskiem do realizacji. Brakuje zdjęcia powerbanku (jest pendrive) i drugiego zdjęcia tabliczki znamionowej (to samo stoi w karcie „Laminat”). Karta marketingu linkuje do /uslugi-dla-marketingu/, więc tę stronę trzeba opublikować najpierw albo razem.
- 13.10: Grawerowanie, park maszynowy: sekcja skopiowana 1:1 ze strony Wycinanie laserowe (5 laserów Trotec). Jedyna różnica: dywizy zamiast półpauz w zakresach mocy. Karta lasera fiber zniknęła razem ze starą sekcją. Uwaga: w pasku liczb stoi „400 W maks. moc cięcia”, a karta SP2000 podaje 180-500 W (tak samo na żywej stronie Wycinanie).
- 13.10: Frezowanie. Napisy „Tea” i „Team” były cięte laserem (plexi lustrzana na sklejce), więc wypadły ze szkicu frezowania. W hero zastąpił je relief „Duka”, a galeria ma 4 prace z frezarki.
- 21.10: Frezowanie, park maszynowy. Frezarki to Kimla CNC Router BPF 2131 i PG CNC 1525 ATC (zleceniodawca). Sekcja ma dwie karty maszyn i kartę laserów Trotec. Parametry ze stron producentów: Kimla, zakres ruchu X × Y 2100 × 3100 mm, oś Z 300 mm, automatyczna wymiana narzędzi, stół próżniowy; PG CNC, pole robocze 1500 × 2500 mm, oś Z 300 mm, magazyn 6 stożków ISO30, stół podciśnieniowy. Wrzeciona celowo pominięte: Kimla podaje HSD 9 kW tylko dla tej konfiguracji z oferty, PG CNC nie podaje mocy. Na szkicu marketingu poprawione na „dwie frezarki CNC”.
- 05.11: Grawerowanie laserowe opublikowane: treść szkicu 2584 jest na stronie 456 (/grawerowanie-laserowe/), szablon page-no-title. Adres, podstrony, menu, tytuł SEO i opis zostały bez zmian, dane strukturalne Service przeniesione ze starej strony. Karta „Marketing i wydarzenia” jest na razie bez linku, bo /uslugi-dla-marketingu/ (2602) to wciąż szkic. Po publikacji tamtej strony trzeba przywrócić link „Grawer dla marketingu”, zdanie nad kartami („Każda z trzech branż ma u nas osobną stronę...”) i margines 14px akapitu karty (skrypt wordpress/pages/grawerowanie/branze_bez_marketingu.py, kopia obok). Kopia starej strony: wordpress/pages/grawerowanie/backup-456-przed-publikacja-nowej-strony.json.
- 05.11: Frezowanie CNC (żywa strona 1011), sekcja „Frezujemy dla przemysłu i dla gastronomii”: na karcie HoReCa zamiast napisu „Tea” (cięty laserem) jest frez w drewnianej płycie klejonej. W galerii realizacji (1397) karty „Tea” i „Team” nadal mają plakietkę „Frezowanie” i kategorię CNC; zleceniodawca przenosi je na wycinanie laserowe.

- 25.11: Zdjęcia dzbanka i szklanki z logo LOT można pokazywać. Karta dodana na początek galerii 1397 (45 kart); przy okazji poprawione liczby przy filtrach, które po usunięciu karty w październiku zostały nieaktualne (Grawerowanie 25, Wycinanie 19, Frezowanie 6).

## Grawerowanie laserowe (szkic 2584)

1. Czy torebka „Lago di Garda” ze zdjęcia jest ze skóry naturalnej (tak podaje galeria realizacji), czy ze sklejki (tak podpisano ją na stronie Produkty)? Jeśli ze sklejki, w tej karcie damy skórzany kapelusz z galerii.
2. Producent i model lasera fiber, moc źródła, pole robocze i liczba takich maszyn. Przydałoby się też zdjęcie tej maszyny do tej sekcji, bo w bibliotece go nie ma.
3. Moce laserów Trotec podajemy w zakresach, tak jak na stronie Wycinanie laserowe. Czy podać moc źródeł zamontowanych w waszych maszynach? Czy Speedy 300 i Speedy 360 to lasery, na których grawerujecie na co dzień? Czy laser fiber to osobna maszyna, czy źródło fiber w Speedy 360 z opcją flexx? Czy macie laser UV (strona HoReCa: „Głowica obrotowa CO2 lub laser UV”) i czy grawerujecie nim szkło? Jakie „inne maszyny do grawerowania” ma na myśli strona Wycinanie laserowe i czy dopisać je tutaj?
4. Czy ten pas logotypów może stać na stronie grawerowania? Które z tych marek zamawiały u was właśnie grawer?
5. (FAQ, pytanie 2) Jaki jest zwykły termin małego zlecenia bez dopłaty? Czy 4-5 dni roboczych dla serii prezentów jest nadal aktualne?
6. (FAQ, pytanie 4) Kto odpowiada, jeśli podczas graweru pęknie szkło powierzone przez klienta, i jak to opisać na stronie?

## Frezowanie CNC (szkic 2585, opublikowany 15.12 jako 1011)

Uwagi Kariny z 15.12 naniesione i strona opublikowana: bez zdania „Jeśli się pomylimy, poprawimy element.”, nowe teksty „Dlaczego Padir” i „Laser i frez razem”, frezowanie tylko w 3 osiach (poprawione też na stronie Usługi dla przemysłu). Pytania niżej nadal są otwarte; w punkcie 7 obróbka 5-osiowa jest już wyjaśniona (nie ma jej).


1. Czy frezujecie metale (aluminium, mosiądz, miedź) i do jakiej grubości? Strona „Usługi dla przemysłu” obiecuje obróbkę metali 3- i 5-osiową, a wpis „Cięcie przemysłowe” mówi, że w usługach skupiacie się na „soft-materiałach”. Obecna strona o frezowaniu ma widoczną sekcję „Frezowanie w metalu” (motoryzacja, lotnictwo, „rygorystyczne normy jakościowe”) i kartę z obróbką 3- i 5-osiową aluminium, mosiądzu i miedzi oraz protokołem pomiarowym. To samo, bez miedzi, stoi w kodzie w opisie usługi dla Google. W szkicu, także w opisie dla Google, tych treści nie ma, a metale dopiszemy po potwierdzeniu.
2. Które z tych materiałów frezujecie na co dzień: dibond, poliwęglan, sklejka WBP, pianka PVC, HIPS, POM, PA6, PP? Czy z tworzyw technicznych robicie też detale montażowe z kieszeniami, gniazdami, otworami i gwintami? Jeśli tak, dopiszemy to w karcie tworzyw. Jakie są maksymalne grubości plexi, MDF i sklejki? Czy polerujecie krawędź plexi po frezie? Czy macie zdjęcie detalu z tworzywa technicznego (np. POM, PA6) albo grubej plexi po frezie? Dziś karta tworzyw powtarza zdjęcie z galerii.
3. Na medalionie wyfrezowano „REPUBLIKA PORTONII”, a karta w galerii realizacji ma tytuł „Republika Portionii”. Która pisownia jest poprawna? Od odpowiedzi zależy tytuł i alt tej karty tutaj i na stronie realizacji.
4. Jaką dokładność frezowania możemy podać w milimetrach i jak mały detal wyfrezujecie (najmniejszy frez, najmniejszy promień wewnętrzny, najcieńsza ścianka)?
5. Czy możemy opisać jedną pracę z frezarki jako case study (wymiary, grubość, czas, typ klienta)? Kandydat: grawerowane ramki dla WOŚP ze strony /case-study-wosp/. Jedno z jej zdjęć (to samo, które stoi wyżej w karcie plexi) pokazuje frez, który robi otwór w płycie Altuglas. Czy formatki i otwory ramek robiliście na frezarce i czy możemy pokazać tę realizację tutaj, razem z nazwą WOŚP i Fundacji Ronalda McDonalda? Pozostałe prace CNC (litera, medalion, „Duka”, „Ajala”) mają w serwisie po jednym zdjęciu, dlatego w tym miejscu nie ma jeszcze kart case study.
6. Czy nośnik ścianki na barce frezowaliście u siebie? Czy to ten sam projekt co ścianka Bondi Sands ze strony o wycinaniu? Czy możemy pokazać zdjęcie tego nośnika?
7. Modele i oś Z już znamy (21.10), obróbki 5-osiowej nie ma (Karina, 15.12). Zostaje: jaka jest moc wrzecion w waszych egzemplarzach (czy podać ją na stronie). Czy możecie przesłać zdjęcie całej maszyny i potwierdzić, że zdjęcie frezu w szarej płycie (plik IMG_20250909_084928, tu i w sekcji „Na czym to polega”) pochodzi z Waszej pracowni? Dwa pozostałe zdjęcia frezu serwis już pokazuje jako Wasze (strona „Usługi dla przemysłu” i case study WOŚP). Od którego roku frezujecie CNC? Rok 2002 z paska liczb serwis łączy głównie z obróbką laserową. Jeśli frezarka doszła później, zaznaczymy to przy liczbie albo podamy rok, od którego frezujecie.
8. Czy któryś z tych klientów zamawiał frezowanie i czy pokazywać pasek logotypów na stronie o frezowaniu? Tekst pod nagłówkiem celowo nie łączy tych marek z frezowaniem.
9. Jakie są typowe terminy frezowania (pojedyncza sztuka, seria, duży format)? Czy obowiązuje minimalna wartość zlecenia (wpis FAQ z 2025 r. podaje 100 zł) i czy „próbka kontrolna gratis dla nowych klientów” obejmuje frezowanie?

## Sprzeczności w obecnym serwisie

Wyszły przy zbieraniu faktów. Szkice ich nie powtarzają, ale warto je wyjaśnić przy okazji.

1. Wejście do pracowni. Kontakt, Wycinanie, Grawerowanie i Frezowanie: „Budynek C2, wejście T9”. Strony Prezenty i Grawerowanie na nożu: „Budynek B8, wejście 1A lub brama po drugiej stronie hali”.
2. Pole robocze Trotec SP2000. Wycinanie i Usługi dla przemysłu: 2510 × 1680 mm. Wpis FAQ: 2500 × 1650 mm.
3. Moc. Wycinanie ma w pasku liczb „400 W maks. moc cięcia”, a w karcie SP2000 „180-500 W”.
4. Frezowanie metali. Usługi dla przemysłu i obecna strona Frezowanie CNC: obróbka 3- i 5-osiowa aluminium, mosiądzu, miedzi. Wpis „Cięcie przemysłowe”: w usługach skupiacie się na miękkich materiałach (pytanie 1 przy frezowaniu).
5. Szkło od 12 sztuk. Szkic grawerowania już tego nie podaje (decyzja z 13.10: bez progu sztuk, najniższa cena realizacji 100 zł, termin do 2 dni albo od ręki za dopłatą). Próg 12 sztuk dalej stoi na żywych stronach Produkty Padir i Usługi dla HoReCa oraz we wpisie „Dlaczego dobre lokale sygnują swoje rzeczy”.


## Case study „Urwana śrubka w broni za kilkadziesiąt tysięcy” (szkic 2626)

Podgląd: https://grawerowanie-laserowe.pl/?page_id=2626&preview=true. Treść z rozmowy z 18.11.2026 (`case-sruba/rozmowa.md`).

Zdjęcia (18.11): ze zdjęć i filmu z 13.10.2026 na stronie jest 5 plików, media 2628-2633 (`case-sruba/media.json`): hero, karabin pod laserem, podstawka, film z laserem przy pracy (bez dźwięku, z kadrem startowym), element broni. Pozostałe przesłane zdjęcia to miniatury 120×160 px, za małe na stronę. Na zdjęciach widać laser znakujący Trotec ProMarker, więc ta nazwa stoi w ramce faktów i w podpisach. Sekcja „Efekt” nie ma zdjęcia.

1. Czy trzpienie przepalał Trotec ProMarker ze zdjęć? Ile trwała obróbka jednej śrubki? W rozmowie padają słowa „rozwierciliśmy” i „przepaliliśmy”, a na stronie stoi laser.
2. Czy element broni ze zdjęcia przy sekcji o grawerze (osobny element w przyrządzie z plexi, zdjęcie z 13.10 godz. 15:22) to ta sama naprawa czy inne zlecenie? Podpis mówi tylko „inny element broni pod tym samym laserem”.
3. Czy klient zgodzi się na pokazanie wpisu z forum (zrzut ekranu, z nickiem albo bez)? Wtedy dodamy zdjęcie do sekcji „Efekt”. Czy możemy podać rodzaj broni (bez marki i numerów)?
4. Czy macie zdjęcie szyny po naprawie w pełnej rozdzielczości? Przesłane zbliżenia szyny ze śrubkami to miniatury.
5. Czy na stronie możemy podać Komendę Główną Policji z nazwy? W jakich latach to było, co grawerowaliście na przestrzelonej broni i mniej więcej ile sztuk?
6. Czy usuwanie urwanych śrubek to stała usługa, także przy innym sprzęcie niż broń? Jak ją wyceniacie? Sekcja kontaktowa prosi o średnicę śrubki.
7. Czy zdanie „Usunięcie zablokowanej śrubki traktujemy jak jej wymianę” jest dla was w porządku? To odpowiedź na pytanie o modyfikację broni; o przepisach nic nie piszemy.
8. Czy grawer na broni to stała usługa, także dla klientów prywatnych? Na jakich częściach broni grawerujecie?
9. Czy wypowiedź z rozmowy możemy podpisać imieniem i nazwiskiem?
10. Czy zostaje adres /case-study/sruba-zablokowana-klejem/? Po publikacji: karta tej historii na stronie /case-study/ (2487).

## Wpis „Logo na dzbanku do mleka i szklance do latte” (szkic wpisu 2644)

Podgląd: https://grawerowanie-laserowe.pl/?p=2644&preview=true. Zdjęcia zestawu od zleceniodawcy z 25.11.2026 (media 2641-2643); pozostałe zdjęcia z biblioteki (2345, 2341, 1891).

1. Ustalone 25.11.2026: zdjęcia z logo LOT możemy pokazywać. Zestaw jest w galerii realizacji jako „Dzbanek i szklanka „LOT”” (pierwsza karta). We wpisie tekst i podpisy mówią nadal o „logo klienta”.
2. Którym laserem robiliście dzbanek (stal) i którym szklankę? Tekst mówi ogólnie: metal laserem fiber, szkło laserem CO₂, tak jak strony Grawerowanie i HoReCa.
3. Czy filiżanki do espresso z porcelany i drewniane podkładki pod filiżanki to rzeczy, które realnie grawerujecie dla kawiarni? Lista „Co jeszcze z kawowego zestawu” bierze je ze strony HoReCa.

## Park maszyn (szkic 2713, /park-maszyn/)

Podgląd po zalogowaniu: https://grawerowanie-laserowe.pl/?page_id=2713&preview=true. Treść w `szkice/park-maszyn/tresc.json`. Zdjęcia producentów czekają na zgodę producentów (`szkice/park-maszyn/zgody-producentow.md`, gotowe maile).

1. **Zdjęcia z hali.** 15.12 przyszło 20 zdjęć; na stronie jest 8 z nich (media 2740-2747, wybór i kadry w `szkice/park-maszyn/zdjecia_hali.py`): SP2000, SP500, Q500, Kimla i PG CNC. Brakuje zdjęć Speedy 360, Speedy 300 i lasera fiber, tam nadal stoją szare pola. Najlepiej bez osób albo z osobami, które zgadzają się na publikację.
2. **Zgody producentów.** Trotec, Kimla i Polska Grupa CNC zastrzegają w regulaminach, że ich zdjęć nie wolno używać bez zgody. Czy wyślecie maile z `zgody-producentow.md` (Padir jest ich klientem), albo czy macie już od nich zdjęcia lub zgodę, np. od dealera?
3. **SP2000.** Aktualna karta Trotec (08.2024) podaje pole 1650 × 2510 mm i moc 60, 100, 200 albo 400 W. Serwis ma 2510 × 1680 mm i 180-500 W (ustalone wcześniej), pasek liczb na 1019 i 456 ma „400 W maks. moc cięcia”, a FAQ 1660 ma 2500 × 1650 mm. Jakie są pole i moc Waszego egzemplarza?
4. **SP500.** Na zdjęciu z 15.12 (media 2742, przeszklona pokrywa) widać na obudowie tylko „…500” i „trotec”; przypisaliśmy je do SP500, bo Q500 wygląda inaczej. Czy to na pewno SP500? Czy Wasz egzemplarz ma opcję przelotową (pass-through)? U Trotec to wyposażenie dodatkowe. Która wersja obudowy (starsza z czerwonym frontem czy nowa z czarnymi bokami)? Serwis podaje moc 60-200 W i wysokość materiału 112 mm, a Trotec 120-200 W i 95 mm. Na stronie Park maszyn tych dwóch liczb na razie nie ma.
5. **Speedy 360.** Strony 1019 i 456 podają prędkość graweru 3,55 m/s. Trotec podaje 3,55 m/s dla Speedy 300, a dla Speedy 360 4,32 m/s. Wygląda na pomyłkę modeli na żywych stronach. Czy Wasz Speedy 360 ma źródło fiber (flexx) i kamerę?
6. **Speedy 300.** Serwis podaje moc 25-120 W, Trotec 50-120 W. Czy ma kamerę na pokrywie (od tego zależy zdjęcie producenta)?
7. **Q500.** Trotec nie ma już strony tego modelu. Czy potwierdzacie pole 1300 × 900 mm i grawer od 4 pt?
8. **Laser fiber.** Osobna maszyna (Trotec ProMarker ze zdjęć z 13.10?) czy źródło fiber w Speedy 360 flexx? Model, moc i pole znakowania. Na stronie stoi bez modelu. Karina w uwagach do huba materiałów (15.12) pisze o „laserach światłowodowych” w liczbie mnogiej; tak stoi teraz na 1212.
9. **Inne maszyny.** Strony 1019 i 456 piszą, że „do grawerowania mamy jeszcze wiele innych maszyn”. Jakie? Czy macie laser UV (wspomina go strona HoReCa)? Na stronie Park maszyn jest tylko 5 laserów CO₂, laser fiber i 2 frezarki.
10. **Kimla BPF 2131.** Konfiguracja egzemplarza: oś Z (producent ma 300, 400 i 500 mm), typ stołu, magazyn narzędzi. Na zdjęciu z 15.12 (media 2746) za stołem stoi listwa z 6 oprawkami narzędzi: czy Kimla ma automatyczną wymianę narzędzi? Jeśli tak, dopiszemy to w parametrach. Dane z 21.10 pochodzą z jednej oferty sprzedaży, nie z karty modelu, więc na stronie Park maszyn ich nie ma (szkic frezowania 2585 podaje je jako fakt).
11. **PG CNC 1525 ATC.** Czy to konfiguracja standardowa (oś Z 300 mm, 6 stożków ISO30, stół podciśnieniowy)? Zdjęcie producenta pokazuje magazyn z 8 uchwytami.
12. **Praca równoległa.** Czy duże serie i pojedyncze zlecenia idą u Was naprawdę równolegle na różnych maszynach? Jak dzielicie pracę między Kimlę i PG CNC? Strona mówi ostrożnie, że „mogą iść równolegle”, bez obietnicy terminu.
13. **Najniższa wartość zamówienia 100 zł.** Czy obowiązuje też przy cięciu i frezowaniu? FAQ strony mówi o całym parku.
14. **Menu.** Gdzie ma stać zakładka „Park maszyn”: w menu głównym obok „O nas”, pod „O nas”, czy tylko w stopce?

## Landingi przedmiotów i materiałów (szkice z 01.12)

Przedmioty pod /grawerowanie-laserowe/przedmioty/ (hub 2652), materiały pod /materialy-do-grawerowania/: strona 1212 zostaje hubem, a jej nowa treść czeka w szkicu 2651. Opis i kolejność publikacji: `szkice/landingi/README.md`. Podgląd po zalogowaniu: https://grawerowanie-laserowe.pl/?page_id=2651&preview=true (materiały) i https://grawerowanie-laserowe.pl/?page_id=2652&preview=true (przedmioty).

Najpierw to, od czego zależy, czy strona w ogóle pójdzie:

1. **Kamień.** Czy grawerujecie kamień laserem? Jakie gatunki (granit, marmur, łupek, otoczaki), którym laserem, jaki największy wymiar i waga, czy grawer wytrzyma na dworze? Kamień jest dziś tylko na starej treści 1212, więc po zmianie zostałby tylko na nowym landingu. Zdjęcie 1380 (jasna płyta z widokiem zamku i kościoła, dziś na 1212): czy to wasza praca, z czego jest płyta i czy obraz zrobił laser, czy frezarka? Jeśli kamienia nie robicie, landing kamienia nie idzie, a karta znika z huba.
2. **Zdjęcia do szarych pól.** Każde zdjęcie z pracowni się przyda:
   - przedmioty: powerbank z logo, kod QR albo Data Matrix na detalu lub tabliczce, seria kubków albo butelek z logo firmy;
   - laminat: tabliczka na drzwi albo z numerem pokoju, tabliczki w kilku kolorach, opis na szafie albo panelu;
   - skóra: etui, okładka notesu, podkładki, wizytownik;
   - filc i tkaniny: logo wygrawerowane na filcowej podkładce albo etui, grawer na tkaninie (np. torba);
   - papier i karton: kartka albo zaproszenie z ażurem, kartonowe pudełko z logo, element z tektury;
   - kamień: ciemna płyta z jasnym napisem, kamień z imieniem i datą, kamień pod laserem;
   - owoce: zbliżenie znaku na skórce, owoce przygotowane na wydarzenie, inny gatunek owocu;
   - plexi: grawer na przezroczystej plexi, najlepiej podświetlonej od krawędzi.
   Gdzie zdjęć nie będzie, galerię usuniemy przed publikacją.
3. **Filc i tkaniny.** Czy filc grawerujecie, czy głównie tniecie? Na stronie są tylko zdjęcia cięcia. Jakie tkaniny grawerujecie (stara 1212 podaje dżins i odzież) i czy gotową odzież też?
4. **Owoce.** Jakie owoce grawerujecie, a których nie polecacie? Co to za duży czerwonopomarańczowy owoc na zdjęciu „WOW!” (2331): dynia hokkaido czy granat? Czy owoc po grawerze nadaje się do jedzenia i ile dni dobrze wygląda? Czy przyjmujecie i odsyłacie owoce kurierem? Stara 1212 mówi o „owocach i żywności”: czy grawerujecie inną żywność?

Pozostałe pytania:

5. **Kupowanie za klienta.** Strony mówią tylko, że materiał w arkuszach (laminat, sklejka, plexi) zwykle zamawiacie. Czy kupujecie też gotowe przedmioty (kieliszki, kubki, pendrive'y, powerbanki), papier ozdobny, filc, kamień, owoce? Strona Produkty wymienia noże wśród wyrobów własnych: czy sprzedajecie noże z grawerem?
6. **Zmywarka.** Czy możemy pisać, że grawer na szkle, kubku termicznym albo nożu wytrzymuje zmywarkę (także gastronomiczną)? Strona HoReCa i wpis 2550 piszą o 2000 cyklach i teście 50 cykli z protokołem; landingi tego nie powtarzają.
7. **Tryb pilny.** Czy grawer w 2 dni albo od ręki za dopłatą dotyczy też serii (np. 50 pendrive'ów, komplet kieliszków), a nie tylko pojedynczych sztuk? Czy w listopadzie i grudniu też?
8. **Kolor.** Czy wypełniacie grawer farbą (szkło, pendrive, kamień) albo złocicie skórę? Landingi mówią teraz, że grawer nie dodaje koloru, a kolorowy napis daje laminat.
9. **Z czego jest to, co widać na zdjęciach** (od tego zależy podpis i strona, na której zdjęcie stoi):
   - tabliczka kotła „Kocioł C.O. NSV-50” (2350): laminat (galeria i Usługi dla przemysłu) czy stal (strona Produkty)? Na hubie jest kartą Laminat;
   - „Skrzynka Fachowca” (2035): napis wygrawerowany w powłoce skrzynki czy na naklejonej tabliczce? Teraz podpisane jako grawer w powłoce, tylko na stronie tabliczek;
   - kapelusz z inicjałami HH (2323): skóra (tak podaje galeria) czy filc wełniany? Na hubie jest kartą Skóra;
   - plakieta „Skalisko” (2354): czy laser zrobił tylko datę i napis, a dzik to odlew plakiety?
   - złota tabliczka na statuetce INSOFT (2340) i okrągła na statuetce z tancerzami (2332): metal czy laminat, i czy tekst grawerował Padir? Na tabliczce tancerzy są imiona osób prywatnych: czy można pokazać zdjęcie w dużym formacie?
   - aniołek „Maja” (2321): plexi lustrzana (galeria) czy biała? Jak powstał złoty napis?
   - obrączka „Stal, czerń” (2348): stal z czarną powłoką, z której laser zdjął napis?
   - litery „Tylko dla personelu” (2352): sklejka malowana czy z okleiną?
   - notes albo kalendarz „2024” z imieniem Aldona (1602): okładka z tkaniny, ekoskóry czy tworzywa? Zdjęliśmy go ze strony filcu do czasu odpowiedzi;
   - nóż „Whiskey in the Jar” (1450, dziś na 1212): wasza realizacja? Stoi w galerii noży.
10. **Ramki dla WOŚP.** Na zdjęciach są z przezroczystej plexi. Zdjęliśmy je ze strony o drewnie; czy pokazać je na stronie o plexi?
11. **Kody QR i Data Matrix.** Czy nanosicie zmienne dane z pliku (inny numer albo kod na każdej sztuce, lista w Excelu albo CSV)? Czy sprawdzacie kody skanerem przed wysyłką? Strona Usługi dla przemysłu obiecuje raport czytelności i zgodność z GS1 oraz ISO/IEC 16022; landing tego nie powtarza. Jaki najmniejszy kod da się czytelnie nanieść? Czy laser fiber robi ciemne oznaczenie na stali nierdzewnej bez zdejmowania materiału i głęboki grawer na części, które się ścierają?
12. **Laser fiber.** Czy ma głowicę obrotową (napis dookoła kubka; wpis 2177 tak pisze)? Jak duży i ciężki przedmiot się pod nim zmieści?
13. **Laminat.** Czy grawerujecie go laserem CO₂ (456 nie wymienia laminatu przy CO₂)? Jakie zestawienia kolorów macie na co dzień? Czy tabliczki oddajecie z taśmą montażową i czy robicie je na zewnątrz? Czy robicie opisy paneli sterujących i szaf elektrycznych?
14. **Tabliczki znamionowe.** Czy robicie zamienniki zniszczonych tabliczek na podstawie zdjęcia (landing tego nie obiecuje)? Z jakiego metalu robicie tabliczki i czy tniecie blachę na wymiar z otworami u siebie? Czy przygotowanie projektu tabliczki jest w cenie?
15. **Skóra.** Strony Produkty, wpisy 2545 i 2293 mówią, że obrabiacie też ekoskórę i skórę syntetyczną; czy dopisać ją do landingu? Czy grawerujecie gotowe, uszyte przedmioty (portfele, torby, paski)? Torebka „Lago di Garda” (2327): skóra naturalna (galeria) czy sklejka (strona Produkty mówi, że torebki Padir są ze sklejki)? Zdjęcia nie ma na stronie o skórze do czasu odpowiedzi.
16. **Papier i karton.** Co znaczą „wykrojniki” na stronie Produkty: płyty wykrojnikowe dla drukarń czy kształty wycinane laserem zamiast wykrojnika? Bombka „Wesołych Świąt” (2355): napis wycięty czy wygrawerowany, dla klienta czy wasza? Jaką najgrubszą tekturę tniecie?
17. **Plexi.** Czy do podświetlanych statuetek i napisów dostarczacie też podstawkę LED? Wylewana czy ekstrudowana plexi (od tego zależy, jak mleczny wychodzi grawer)?
18. **Szkło.** Czy grawerujecie kryształ, pełne butelki (wino, szampan) i serie butelek dla producentów? Czy macie laser UV (strona HoReCa o nim wspomina)? Próg 12 sztuk: pytanie 5 w sekcji „Sprzeczności”.
19. ~~Przekierowanie starej strony noży~~: zrobione 02.12 razem z publikacją przedmiotów (301 na landing noży, stara strona 2228 jest szkicem).

Materiały (nowa treść 1212 i 11 landingów, w tym ceramika) są opublikowane od 07.12 na polecenie Michała. Pytanie 1 (czy grawerujecie kamień) nadal czeka: landing kamienia stoi na podstawie starej treści 1212.

20. **Ceramika** (landing dodany 07.12 na prośbę Michała; źródło w serwisie tylko strona HoReCa „Porcelana i metal” i strona Produkty o zastawie):
    - Jakie rodzaje grawerujecie: porcelana, kamionka, fajans, ceramika bez szkliwa, płytki? Którym laserem? Czy napis może iść dookoła kubka?
    - Jak wygląda grawer na szkliwie: matowy, jaśniejszy od tła, w kolorze szkliwa? Czy na kolorowym szkliwie laser odsłania jasny czerep? Czy używacie pasty albo farby do znakowania? Jak wychodzi na naczyniach ze wzorem albo złoceniem? Landing mówi na razie tylko „powierzchniowy i jednobarwny”.
    - Czy szkliwo może pęknąć albo odprysnąć pod wiązką i kto odpowiada za naczynie klienta?
    - Podstawki ze strony HoReCa („Porcelana i metal”): ceramiczne czy metalowe? Na landingu ich nie ma.
    - Próg 12 sztuk ze strony HoReCa („Zastawa, którą już masz”): czy dotyczy porcelany, czy pojedynczy kubek robicie za najniższą cenę 100 zł? Landing obiecuje pojedynczy kubek na prezent.
    - Czy kupujecie porcelanę za klienta, czy grawerujecie tylko przywiezione naczynia?
    - Zdjęcia: talerz albo filiżanka z logo lokalu, zbliżenie znaku na szkliwie, kilka naczyń z jednym znakiem. Dziś landing i karta na hubie mają rysunek filiżanki.

Przedmioty (hub 2652 i 6 landingów) są opublikowane od 02.12 za zgodą Michała. Pytania 5-9, 11, 12, 14 i 18 nadal ich dotyczą: odpowiedzi mogą dodać treść albo zdjęcia (szare pola przy kubkach, pendrive'ach i kodach QR nie poszły na żywą stronę).

Do Michała (nie do klienta): czy w Senuto fraza „grawerowane przedmioty” ma wolumen, czy hub 2652 lepiej ustawić na „grawerowanie przedmiotów” albo „przedmioty z grawerem”?

## Kariera (/kariera/, opublikowana 22.12.2026)

1. **Dane kandydatów.** Polityka prywatności opisuje tylko formularz kontaktowy i newsletter. Kto i jak długo przechowuje CV? Potrzebna jest klauzula informacyjna dla kandydatów (art. 13 RODO) na stronie Kariera albo w polityce prywatności.
2. **Wynagrodzenie.** Od 24.12.2025 pracodawca musi podać kandydatowi kwotę albo widełki: w ogłoszeniu, przed rozmową albo najpóźniej przed podpisaniem umowy. W ogłoszeniu ich nie ma; dopisać czy podajecie na rozmowie?
3. **Do kiedy trwa rekrutacja?** Po jej zakończeniu ogłoszenie trzeba zdjąć.
