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

## Frezowanie CNC (szkic 2585)

1. Czy frezujecie metale (aluminium, mosiądz, miedź) i do jakiej grubości? Strona „Usługi dla przemysłu” obiecuje obróbkę metali 3- i 5-osiową, a wpis „Cięcie przemysłowe” mówi, że w usługach skupiacie się na „soft-materiałach”. Obecna strona o frezowaniu ma widoczną sekcję „Frezowanie w metalu” (motoryzacja, lotnictwo, „rygorystyczne normy jakościowe”) i kartę z obróbką 3- i 5-osiową aluminium, mosiądzu i miedzi oraz protokołem pomiarowym. To samo, bez miedzi, stoi w kodzie w opisie usługi dla Google. W szkicu, także w opisie dla Google, tych treści nie ma, a metale dopiszemy po potwierdzeniu.
2. Które z tych materiałów frezujecie na co dzień: dibond, poliwęglan, sklejka WBP, pianka PVC, HIPS, POM, PA6, PP? Czy z tworzyw technicznych robicie też detale montażowe z kieszeniami, gniazdami, otworami i gwintami? Jeśli tak, dopiszemy to w karcie tworzyw. Jakie są maksymalne grubości plexi, MDF i sklejki? Czy polerujecie krawędź plexi po frezie? Czy macie zdjęcie detalu z tworzywa technicznego (np. POM, PA6) albo grubej plexi po frezie? Dziś karta tworzyw powtarza zdjęcie z galerii.
3. Na medalionie wyfrezowano „REPUBLIKA PORTONII”, a karta w galerii realizacji ma tytuł „Republika Portionii”. Która pisownia jest poprawna? Od odpowiedzi zależy tytuł i alt tej karty tutaj i na stronie realizacji.
4. Jaką dokładność frezowania możemy podać w milimetrach i jak mały detal wyfrezujecie (najmniejszy frez, najmniejszy promień wewnętrzny, najcieńsza ścianka)?
5. Czy możemy opisać jedną pracę z frezarki jako case study (wymiary, grubość, czas, typ klienta)? Kandydat: grawerowane ramki dla WOŚP ze strony /case-study-wosp/. Jedno z jej zdjęć (to samo, które stoi wyżej w karcie plexi) pokazuje frez, który robi otwór w płycie Altuglas. Czy formatki i otwory ramek robiliście na frezarce i czy możemy pokazać tę realizację tutaj, razem z nazwą WOŚP i Fundacji Ronalda McDonalda? Pozostałe prace CNC (litera, medalion, „Duka”, „Ajala”) mają w serwisie po jednym zdjęciu, dlatego w tym miejscu nie ma jeszcze kart case study.
6. Czy nośnik ścianki na barce frezowaliście u siebie? Czy to ten sam projekt co ścianka Bondi Sands ze strony o wycinaniu? Czy możemy pokazać zdjęcie tego nośnika?
7. Modele i oś Z już znamy (21.10). Zostaje: czy robicie obróbkę 5-osiową i jaka jest moc wrzecion w waszych egzemplarzach (czy podać ją na stronie). Czy możecie przesłać zdjęcie całej maszyny i potwierdzić, że zdjęcie frezu w szarej płycie (plik IMG_20250909_084928, tu i w sekcji „Na czym to polega”) pochodzi z Waszej pracowni? Dwa pozostałe zdjęcia frezu serwis już pokazuje jako Wasze (strona „Usługi dla przemysłu” i case study WOŚP). Od którego roku frezujecie CNC? Rok 2002 z paska liczb serwis łączy głównie z obróbką laserową. Jeśli frezarka doszła później, zaznaczymy to przy liczbie albo podamy rok, od którego frezujecie.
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

## Landingi przedmiotów i materiałów (szkice 2651-2664)

Proste strony pod /grawerowanie-laserowe/przedmioty/ i /grawerowanie-laserowe/materialy/, opis w `szkice/landingi/README.md`. Podgląd: https://grawerowanie-laserowe.pl/?page_id=2652&preview=true (przedmioty) i https://grawerowanie-laserowe.pl/?page_id=2651&preview=true (materiały).

1. Zdjęcia do szarych pól: powerbank z logo, kod QR albo Data Matrix wygrawerowany na detalu, seria kubków z logo firmy, tabliczki z laminatu w różnych kolorach, opisy na panelu z laminatu, etui albo okładka ze skóry, skórzane podkładki. Każde zdjęcie z waszej pracowni się przyda, im więcej, tym lepiej.
2. Czy kupujecie przedmioty za klienta (kieliszki, kubki, pendrive'y, powerbanki), czy klient zawsze przywozi własne? Strony mówią tylko, że materiał w arkuszach (laminat, sklejka, plexi) zwykle zamawiacie, a o gotowe przedmioty trzeba zapytać przy wycenie.
3. Kody: czy nanosicie zmienne dane z pliku, czyli inny numer albo kod na każdej sztuce? Czy sprawdzacie kody skanerem albo weryfikatorem przed wysyłką? Strona „Usługi dla przemysłu” obiecuje raport czytelności; landing tego nie powtarza, dopóki nie potwierdzicie.
4. Laminat: jakie kolory i grubości macie na co dzień? Czy robicie tabliczki z laminatu na zewnątrz albo z taśmą klejącą?
5. Tabliczki z metalu: z jakiego metalu je robicie (stal, aluminium anodowane, mosiądz) i czy wycinacie je u siebie, czy grawerujecie gotowe płytki?
6. Szkło i skóra w kolorze: czy wypełniacie grawer farbą albo złocicie skórę? Landingi mówią teraz, że grawer na szkle jest tylko matowo biały, a złocenie to inna technika.
7. Zdjęcie torebki „Lago di Garda” stoi na stronie o skórze. To samo pytanie co przy stronie Grawerowanie: skóra naturalna czy sklejka?
8. Po publikacji: przekierowanie 301 ze starej strony /grawerowanie-laserowe/grawerowanie-na-nozu/ na nowy landing noży (zdjęcia i treść przechodzą na landing). Proponujemy też przekierować /materialy-do-grawerowania/ na nowy hub materiałów, bo obie strony odpowiadają na to samo pytanie. Hub wymienia też kamień, papier, filc, tkaniny i owoce, więc lista z tamtej strony nie zginie.

