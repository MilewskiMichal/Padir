"""Składa braki.json z wyników przeglądu (wynik.json) po poprawkach z weryfikacji.
Użycie: python3 dane.py <katalog z wynik.json, dane/ i adresy.json>"""
import json, re, sys, os, html
S = sys.argv[1].rstrip('/') + '/'
D = json.load(open(S + 'wynik.json'))['strony']
B = 'https://grawerowanie-laserowe.pl/'
URL = {(x.replace(B, '').strip('/').replace('/', '__') or 'home'): x for x in json.load(open(S + 'adresy.json'))}
PM, PP, BL = 'materialy-do-grawerowania__grawerowanie-', 'grawerowanie-laserowe__przedmioty__grawerowane-', 'blog__'
NAZWY = {'home': 'Strona główna', 'o-nas': 'O nas', 'kontakt': 'Kontakt', 'polityka-prywatnosci': 'Polityka prywatności', 'case-study-wosp': 'Case study: ramki dla WOŚP',
 'grawerowanie-laserowe__prezenty': 'Prezenty', 'uslugi-dla-horeca': 'Usługi dla HoReCa', 'uslugi-dla-przemyslu': 'Usługi dla przemysłu', 'produkty': 'Produkty',
 'case-study': 'Lista case study', 'case-study__zamek-sulkowskich': 'Case study: Zamek Sułkowskich', 'przykladkowe-realizacje': 'Realizacje', 'kariera': 'Kariera',
 'kariera__operator-operatorka-plotera-laserowego-i-frezarki-cnc': 'Kariera: oferta operator / operatorka', 'blog': 'Blog (lista wpisów)', 'grawerowanie-laserowe': 'Grawerowanie laserowe',
 'wycinanie-laserowe': 'Wycinanie laserowe', 'frezowanie-cnc': 'Frezowanie CNC', 'grawerowanie-laserowe__przedmioty': 'Przedmioty (lista)', 'materialy-do-grawerowania': 'Materiały (lista)',
 PP+'kieliszki': 'Przedmioty: kieliszki', PP+'kody-qr-i-data-matrix': 'Przedmioty: kody QR i Data Matrix', PP+'kubki-i-butelki-termiczne': 'Przedmioty: kubki i butelki', PP+'noze': 'Przedmioty: noże',
 PP+'pendrive-i-powerbanki': 'Przedmioty: pendrive\'y i powerbanki', PP+'tabliczki-znamionowe': 'Przedmioty: tabliczki znamionowe',
 **{PM+k: 'Materiały: '+v for k, v in {'drewna': 'drewno', 'laminatu': 'laminat', 'metalu': 'metal', 'plexi-i-tworzyw': 'plexi i tworzywa', 'skory': 'skóra', 'szkla': 'szkło', 'filcu-i-tkanin': 'filc i tkaniny', 'kamienia': 'kamień', 'owocow': 'owoce', 'papieru-i-kartonu': 'papier i karton', 'ceramiki': 'ceramika'}.items()},
 BL+'category__frezowanie-cnc': 'Kategoria: Frezowanie CNC', BL+'category__grawerowanie': 'Kategoria: Grawerowanie', BL+'category__ogolne': 'Kategoria: Ogólne', BL+'category__uncategorized': 'Kategoria: Uncategorized', BL+'category__wycinanie-laserowe': 'Kategoria: Wycinanie laserowe',
 BL+'author__michal-milewski': 'Strona autora: Michał Milewski', BL+'author__patrycja-oleksiak': 'Strona autorki: Patrycja Oleksiak'}
def klucz(p):
    m = [s['nazwa'] for s in D if s['nazwa'] == p or s['nazwa'].startswith(p)]
    assert m, p
    return m[0] if p not in m else p
# (strona, numer) -> None usuwa, dict podmienia pola
Z = {}
def z(p, i, **k): Z[(klucz(p), i)] = k or None
for p, i in (('home', 1), ('kontakt', 0), ('grawerowanie-laserowe__prezenty', 1), ('materialy-do-grawerowania', 0), (BL+'5-branz', 3), (BL+'5-branz', 2), (BL+'ciecie-przemyslowe', 0), (BL+'ciecie-przemyslowe', 1),
    (BL+'co-mozna', 1), (BL+'co-mozna', 2), (BL+'co-mozna', 8), (BL+'faq', 0), (BL+'faq', 5), (BL+'frezowanie-cnc-w', 0), (BL+'firmowe', 3), (BL+'grawer-laserowy-czy', 0), (BL+'grawer-laserowy-czy', 4), (BL+'grawerowane-przyszlosc', 1), (BL+'grawerowane-przyszlosc', 4),
    (BL+'grawerowanie-laserowe-jako', 0), (BL+'grawerowanie-laserowe-jako', 6), (BL+'grawerowanie-laserowe-kiedy', 0), (BL+'grawerowanie-laserowe-w-biznesie', 1), (BL+'grawerowanie-laserowe-w-przemysle', 0), (BL+'grawerowanie-laserowe-w-przemysle', 1), (BL+'grawerowanie-laserowe-w-przemysle', 2), (BL+'grawerowanie-laserowe-w-przemysle', 3),
    (BL+'ciecie-laserowe', 1), ('materialy-do-grawerowania', 1), ('grawerowanie-laserowe', 1), ('blog', 8), (BL+'category__ogolne', 1), (BL+'category__frezowanie-cnc', 1), (BL+'category__grawerowanie', 2), (BL+'category__wycinanie-laserowe', 1), (BL+'author__michal', 3), (BL+'author__patrycja', 3),
    (BL+'frezowanie-drewna', 1), (BL+'grawer-jako-prezent', 3), (BL+'grawerowanie-laserowe-kiedy', 4), (BL+'grawerowanie-w-metalu', 0), (BL+'category__grawerowanie', 0), (BL+'category__uncategorized', 2), ('blog', 2)): z(p, i)
z('home', 5, co='Zdjęcie stockowe udaje pracownię Padiru, a są już prawdziwe zdjęcia z hali.', dowod='Sekcja „Na temat Padir”: brodaty mężczyzna przy maszynie z banku zdjęć.')
z('home', 0, dowod='Sekcja „Poznaj nasze Torebki Praga by Padir”. Działające adresy: /torebki/sklep/?seria=Warm i /torebki/sklep/?seria=Kolors.')
z('o-nas', 3, waga='warto', dowod='Opis w Google: „16 tysięcy zrealizowanych projektów i 2500 klientów rocznie”. Na stronie: 33 000+ projektów i 650+ klientów rocznie.')
z('o-nas', 4, dowod='Nagłówek: robotnik w kasku, na komputerze rozmyty. Historia firmy i Centrum Nauki Kopernik: też zdjęcia z banku. Prawdziwe zdjęcia z hali są już w bibliotece mediów.')
z('o-nas', 6, co='Na telefonie nagłówek wychodzi poza ekran i strona lekko przesuwa się w bok.', dowod='Nagłówek „Zaufaj doświadczeniom innych”.')
z('kontakt', 1, co='Formularz ma stary wygląd: surowy przycisk wyboru pliku i zgoda przyklejona do linii pola.', dowod='Lewa kolumna, na komputerze i telefonie. Strony w nowym stylu mają ten sam formularz ładniej ułożony.')
z('kontakt', 3, dowod='Sekcja „Skontaktuj się z konkretną osobą”, na komputerze.')
z('case-study-wosp', 5, dowod='„Grawerowa / ne ramki dla małych artystów”.')
z('grawerowanie-laserowe__prezenty', 9, dowod='„Grawerowa / ne Prezenty na Każdą Okazję”.')
z('uslugi-dla-horeca', 0, co='Cztery przyciski nic nie robią.', dowod='„Co grawerujemy” w nagłówku oraz „Zobacz zakres” na kartach Hotele, Restauracje, Bary i kawiarnie. Brakuje miejsca, do którego mają przewinąć stronę.')
z('uslugi-dla-horeca', 8, dowod='„sztuk dla sieci hotelowych”, „typowy czas realizacji”, „roku w branży”: drobny, cienki, jasnoszary napis na białym.')
z('uslugi-dla-przemyslu', 0, dowod='Brakuje miejsca, do którego ma przewinąć stronę: sekcji „Wszystko, czego potrzebuje Twoja linia produkcyjna”.')
z('uslugi-dla-przemyslu', 8, dowod='„dla przemysłu.” styka się z „Trwałe oznaczenia laserowe...”. Podpisy „dokładność pozycjonowania” i „typowa seria” są jasnoszare na białym.')
z('produkty', 3, waga='drobne', co='Opis torebki dla Google i czytników ekranu mówi o sklejce, a w Realizacjach ta sama torebka jest ze skóry.', dowod='Torebka „Lago di Garda”. Klient tego opisu na stronie nie widzi.')
z('produkty', 4, dowod='Linia nad „© M&M Sales Consulting” urywa się w 3/4 szerokości, a logo stoi dalej od brzegu niż na innych stronach.')
z('case-study', 0, dowod='„Jak powstają rzeczy,których nie ma w katalogu.”, „Dwie historie,które warto przeczytać”, „Twój projekt teżmoże być nietypowy.”')
z('case-study__zamek-sulkowskich', 0, dowod='„Ubranko dla Zamku Sułkowskich” i akapit pod spodem. Reszta strony ma normalne marginesy.')
z('case-study__zamek-sulkowskich', 2, co='Ilość tkaniny i wymiary elementów nie zgadzają się bez wyjaśnienia.', dowod='„800 metrów bieżących” tkaniny, a „dziesięć elementów, każdy po piętnaście metrów” to 150 m. Do wyjaśnienia z Padirem.')
z('przykladkowe-realizacje', 0, dowod='Karta: „Litery ze sklejki”. Na stronie plexi to samo zdjęcie jest już opisane poprawnie.')
z('przykladkowe-realizacje', 2, dowod='Druga i trzecia karta galerii mają plakietkę „Frezowanie”. Po przeniesieniu liczniki: Wycinanie 21, Frezowanie 4. Miałeś to zrobić sam.')
z('przykladkowe-realizacje', 3, co='Dziesięć zdjęć jest rozmytych, bo galeria pokazuje miniatury zamiast większych plików.')
z('przykladkowe-realizacje', 6, dowod='Kontakt jest dopiero na samym końcu.')
z('kariera__operator', 1, co='Oferta nie ma znacznika oferty pracy dla Google, więc nie trafi do wyników z ofertami pracy.', dowod='Brakuje ustrukturyzowanego opisu (JobPosting). Wymaga daty końca rekrutacji i najlepiej wynagrodzenia.')
z('blog', 0, dowod='6 z 24 kart na pierwszej stronie, m.in. „Wycinanie laserowe...”, „Co można wygrawerować laserem...”, „Obróbka tworzyw sztucznych”.')
z('grawerowanie-laserowe', 0, dowod='Na Frezowaniu CNC te same bloki są już granatowe.')
z('grawerowanie-laserowe', 4, dowod='Karta Speedy 360: „Prędkość graweru do 3,55 m/s”. Trotec podaje tę wartość dla Speedy 300, a dla Speedy 360 4,32 m/s. To samo na Wycinaniu.')
z('wycinanie-laserowe', 0, dowod='Prawy dolny róg ikon kroków 01-04, na komputerze i telefonie.')
z('wycinanie-laserowe', 1, dowod='Kliknięcie przerzuca na górę strony. Takich case study nie ma w serwisie.')
z('wycinanie-laserowe', 2, dowod='„Ścianka fotograficzna Bon...”, „letni event” bez „nad”. Tekst i zdjęcia wychodzą poza białą kartę.')
z('wycinanie-laserowe', 3, dowod='Widać „Personaliza / MDF lakierowan”, „Oznakowan / litery”, „Prototyp / linia produkcyjn”.')
z('wycinanie-laserowe', 10, dowod='Karta „Nowoczesne technologie”, pas „Elewacja budynku na event”, blok „Park maszynowy laserów Trotec” i 5 kart maszyn.')
z('frezowanie-cnc', 4, dowod='„Obie same wymieniają narzędzia z magazynu”, „2 frezarki CNC z automatyczną wymianą narzędzi”. Klient jeszcze tego nie potwierdził.')
z('materialy-do-grawerowania', 3, dowod='Pytania: „Mojego materiału nie ma na liście. Co wtedy?”, „Czy grawer może mieć kolor?”, „Czy możecie zamówić materiał za mnie?”.')
z('materialy-do-grawerowania', 4, co='Opis dla Google i zdjęcie do udostępniania są jeszcze ze starej wersji strony. Opis pomija laminat, ceramikę, filc, papier, kamień i owoce.', dowod='Opis: „Sprawdź, na czym grawerujemy: szkło, stal, plexi, drewno, skóra, sklejka i tworzywa...”.')
z(PM+'laminatu', 0, dowod='Na całej stronie jest jedno zdjęcie: tabliczka kotła w nagłówku.')
z(PM+'laminatu', 2, dowod='To samo zdjęcie „Kocioł C.O. NSV-50”. Do potwierdzenia u klienta, co to jest.')
z(PM+'metalu', 0, dowod='Strona zachęca przy tym do pojedynczych sztuk: „Robimy pojedyncze sztuki z dedykacją”.')
z(PM+'metalu', 1, dowod='FAQ: „W naszych realizacjach jest MacBook z wygrawerowaną grafiką.” Zdjęcie jest w galerii Realizacje.')
z(PM+'szkla', 0, dowod='Nagłówek zachęca do zamówień „od jednej sztuki na prezent”.')
z(PM+'plexi-i-tworzyw', 1, dowod='Okrągła tabliczka na statuetce z tancerzami. Po powiększeniu tekst da się przeczytać.')
z(PM+'kamienia', 0, dowod='Nie wiadomo też, czy praca ze zdjęcia jest Padiru. Pytanie czeka na liście do klienta.')
z(PM+'kamienia', 4, dowod='Brakuje linku choćby z Grawerowania laserowego.')
z(PM+'owocow', 2, dowod='FAQ „Jakie owoce można grawerować?”: „Na zdjęciu u góry strony widać grawer na jabłkach i gruszce.”')
z(PM+'ceramiki', 0, dowod='Przy udostępnianiu linku też pokazuje się samo logo.')
z(PM+'ceramiki', 2, dowod='Na HoReCa jest „Porcelana i metal. Talerze, kubki, filiżanki do espresso”, bez odnośnika.')
z(BL+'5-branz', 0, dowod='Koniec wpisu. Stary formularz siedzi w treści wpisu, nowy w szablonie.')
z(BL+'5-branz', 1, co='Zakończenie jest wklejone dwa razy.', dowod='„Grawerowanie laserowe jest niezwykle skutecznym sposobem na zwiększenie sprzedaży...”, lista 5 punktów i akapit pod nią.')
z(BL+'5-branz', 4, dowod='Wpisy w nowym stylu mają w tym miejscu ramkę z przyciskiem.')
z(BL+'5-branz', 6, dowod='Sekcja „Dlaczego w jubilerstwie kochają grawer laserowy?”.')
z(BL+'5-branz', 7, dowod='„Branża elektroniczna - nowoczesność w spersonalizowanym wydaniu”.')
z(BL+'5-branz', 10, dowod='Nagłówek i zdjęcie po akapicie „Pamiętam, jak podczas jednej z konferencji...”.')
z(BL+'author__patrycja', 4, dowod='Imię i nazwisko w dwóch liniach, prawa połowa pusta.')
z(BL+'category__frezowanie-cnc', 2, dowod='Dotyczy wszystkich kategorii.')
z(BL+'category__frezowanie-cnc', 3, dowod='Tak samo na wszystkich pięciu kategoriach.')
z(BL+'category__grawerowanie', 4, dowod='Góra strony.'); z(BL+'category__wycinanie-laserowe', 2, dowod='Góra strony.')
z(BL+'category__ogolne', 0, dowod='„FAQ, czyli odpowiedzi na najczęściej zadawane pytania klientów”.')
z(BL+'category__uncategorized', 0, dowod='Nazwa stoi w nagłówku strony, na każdej karcie, w tytule dla Google i w ścieżce nad tymi wpisami.')
z(BL+'ciecie-laserowe', 0, dowod='Kolumny „Na co zwrócić uwagę” nie widać wcale.')
z(BL+'ciecie-laserowe', 4, dowod='„Wyceń swój projekt” i „Zobacz realizacje”.')
z(BL+'ciecie-przemyslowe', 2, waga='warto', co='Wpis wspomina o osi obrotowej, a Padir frezuje tylko w 3 osiach.', dowod='„W opcji dostaniesz sondy..., oś obrotową”. To opis z katalogu producenta, ale czyta się jak oferta.')
z(BL+'ciecie-przemyslowe', 4, dowod='Brakuje choćby porównania krawędzi po laserze i po frezie.')
z(BL+'ciecie-przemyslowe', 5, dowod='„Masz szkic lub plik i nie wiesz, którą drogą pójść? Wyślij krótki brief.” to zwykły akapit.')
z(BL+'co-mozna', 4, dowod='„zobacz nasz inny artykuł pod linkiem: https://...”')
z(BL+'firmowe', 2, dowod='„Na czym grawer wychodzi dobrze”: kolumny „Typowe prezenty” nie widać.')
z(BL+'frezowanie-cnc-w', 2, dowod='Nagłówek i niemal taki sam kadr w treści.')
z(BL+'frezowanie-drewna', 0, waga='warto', dowod='Wpis powinien być w kategorii Frezowanie CNC.')
z(BL+'frezowanie-drewna', 4, dowod='Grafika w nagłówku jest za mała i rozmyta.')
z(BL+'grawer-jako-prezent', 0, dowod='Łyżeczki z grawerem przy liście pomysłów: 78 x 104 piksele na komputerze, 19 x 25 na telefonie.')
z(BL+'grawer-jako-prezent', 1, waga='warto', dowod='„Grawer jako prezent na urodziny”.')
z(BL+'grawerowanie-laserowe-kiedy', 1, waga='warto', dowod='„Grawerowanie laserowe - kiedy warto...”.')
z(BL+'obrobka', 0, waga='warto', dowod='„Obróbka tworzyw sztucznych”.')
z(BL+'wycinanie-laserowe-precyzyjne', 1, waga='warto', dowod='Wpis powinien być w kategorii Wycinanie laserowe.')
z(BL+'grawer-w-horeca', 3, co='Obietnice trwałości bez potwierdzenia klienta.')
z(BL+'grawer-w-horeca', 5, dowod='„Zobacz zakres dla HoReCa” i „Zobacz realizacje”.')
z(BL+'grawer-laserowy-czy', 3, dowod='Jedyny obraz to stockowe zdjęcie w nagłówku.')
z(BL+'grawerowane-przyszlosc', 3, dowod='Grafika w nagłówku jest też za mała i rozmyta.')
z(BL+'grawerowanie-laserowe-jako', 1, dowod='Lewy górny róg zdjęcia. Do tego angielskie „LASER ENGRAVING” na desce. Obie grafiki we wpisie są sztuczne.')
z(BL+'grawerowanie-w-jubilerstwie', 0, co='Trzy martwe linki.', dowod='„Grawerowanie laserowe biżuterii”, „grawerowanie na obrączkach”, „grawerowanie laserowe”.')
z(BL+'grawerowanie-w-jubilerstwie', 2, dowod='Na zdjęciu „R... ROAD” i nieczytelne znaki. Plik jest za mały.')
z(BL+'grawerowanie-w-metalu', 4, dowod='W treści nie ma ani jednego zdjęcia.'); z(BL+'grawerowanie-w-metalu', 5, dowod='Na komputerze i telefonie.')
z(BL+'jak-dziala', 1, waga='warto', co='W kartach Drewno, Metal, Szkło zostały niewidoczne angielskie nagłówki z szablonu. Klient widzi puste miejsce, Google czyta tekst.', dowod='„Strategic ulting”, „Digital Marketing”, „Technology Solutions”.')
z(BL+'jak-dziala', 2, dowod='„Największa zaleta lasera jest taka, że pracuje bez kontaktu z materiałem...”, dwa razy.')
z(BL+'jak-dziala', 6, dowod='Metal pod laserem.')
z(BL+'jak-przygotowac', 0, dowod='Sekcja „Wybór materiału”, litery R.')
z(BL+'jak-przygotowac', 3, co='Dwa martwe linki.', dowod='„Grawerowanie metalu” i „Grawerowanie skóry”, choć strony obu materiałów już istnieją.')
z(BL+'jakie-materialy', 0, dowod='Ponad 2000 słów o drewnie, metalu, plexi, szkle, skórze i tkaninach.'); z(BL+'jakie-materialy', 5, dowod='Zdjęcie jest mniejsze niż miejsce na nie.')
z(BL+'kod-data', 0, co='Na telefonie cała strona przewija się w bok, po prawej zostaje biały pas.', dowod='Sekcja „GS1 Digital Link”: przykładowy długi adres nie łamie się do nowego wiersza.')
z(BL+'kod-data', 1, dowod='„Data Matrix czy QR”: kolumna „QR” jest poza ekranem.')
z(BL+'kod-data', 2, dowod='Wpis linkuje tylko do Usług dla przemysłu i Kontaktu.'); z(BL+'kod-data', 3, dowod='Na detalu jest tylko napis „WBET-DS-18”.')
z(BL+'metalowe', 0, dowod='„naklejki techniczne” nachodzi na „Kocioł C.O.”, podtytuł na „Typ”.')
z(BL+'metalowe', 1, dowod='W serwisie jest gotowa strona Przedmioty: tabliczki znamionowe.')
z(BL+'personalizowane', 1, dowod='„Technologia w Personalizowanym Wydaniu”.'); z(BL+'personalizowane', 7, dowod='„Skrzynki i kartony na Wino z Grawerem”, kreska pod „Życzymy Wesołych Świąt”.')
z(BL+'obrobka', 1, dowod='To samo zdjęcie ilustruje drewno we wpisie o przygotowaniu projektu.')
z(BL+'wycinanie-laserowe-precyzyjne', 0, dowod='Koniec sekcji „Zastosowania wycinania laserowego”. Pliku zdjęcia nie ma już na serwerze.')
z(BL+'wycinanie-laserowe-precyzyjne', 6, dowod='Porównanie laserów z frezarką i kroki procesu. W krokach ostatni, „Wysyłka”, dochodzi do krawędzi.'); z(BL+'wycinanie-laserowe-precyzyjne', 8, dowod='Kolumna „Gdzie się sprawdza”.')
z(BL+'wycinanie-laserowe-vs', 5, dowod='Operator w masce z ręką tuż przy pracującym frezie.')
z(BL+'michal-i-jego', 0, dowod='„mówi coś więcej niż tylko hej, kupiłem” (koniec sekcji) oraz „nie tylko jako efektu końcowego, ale przedewszystkim” (koniec wiersza).')
z(BL+'znakowanie-grawerem', 0, dowod='Stary trzeba usunąć z treści wpisu.')
z(BL+'znakowanie-przedmiotow', 2, waga='drobne', co='Niejasne zdanie o grawerze na silikonie.'); z(BL+'znakowanie-przedmiotow', 5, dowod='Butelka z imieniem „Sylwia”.')
DODAJ = {'uslugi-dla-horeca': [('warto', 'Niepotwierdzone obietnice trwałości.', '„ponad 2000 cykli zmywarki bez śladu zużycia” i „50 cykli zmywarki przed wysyłką, z protokołem dla klienta”.')],
 'produkty': [('warto', 'PVC jest wśród materiałów do cięcia laserem, a własny blog pisze, że się nie nadaje.', 'Karta „Plexi i tworzywa”. Decyzja klienta czeka.'), ('warto', 'Strona obiecuje cięcie metali, o którym Wycinanie laserowe nie mówi. Do potwierdzenia u klienta.', 'Karta „Metal”: „cięcie metali miękkich: aluminium, miedzi, mosiądzu”.')],
 'home': [('warto', 'Literówka w bloku „Nie Czekaj”.', '„rozwiązania dopasowego do Twoich potrzeb”, powinno być „dopasowanego”.'), ('drobne', 'Brak przecinka w nagłówku.', '„Materiały w których grawerujemy”, powinno być „Materiały, w których”.')],
 'o-nas': [('warto', 'Literówka w bloku „Nie Czekaj”.', '„najbardziej dopasowego”, powinno być „dopasowanego”.'), ('warto', 'Po udostępnieniu linku na Facebooku albo LinkedIn pokazuje się przykładowe zdjęcie z motywu WordPressa.', 'Turysta przed budynkiem zamiast zdjęcia Padiru.')],
 'uslugi-dla-przemyslu': [('drobne', 'Dwa kolejne zdjęcia nie pasują do podpisów.', 'Przy wycinaniu jest ładowarka enel X, przy tworzywach technicznych logo BOKO.')]}
def czysc(t):
    t = re.sub(r'"([^"]*)"', r'„\1”', t)
    for a, b in ((r'\s*\(sprawdzone (na żywo|curl-em)\)', ''), (r'Zrzut 1440: ', 'Na komputerze: '), (r'(Zrzut 390|390 px): ', 'Na telefonie: '), (r'1440 px: ', 'Na komputerze: '), (r', szerokość 1440', ''), (r'\blandingami\b', 'stronami przedmiotów i materiałów'), (r'\blandingiem\b', 'stroną'), (r'\blandingu\b', 'strony'), (r'\blandingi\b', 'strony'), (r'\blandingów\b', 'gotowych stron'), (r'Landing\b', 'Strona'), (r'\blanding\b', 'strona'), (r'\bz stroną\b', 'ze stroną'), (r'\bw hubie\b', 'na liście'),
        (r'\s*Tło rgb[^.]*\.', ''), (r'[—–]', '-')): t = re.sub(a, b, t)
    return t.strip()
OPIS_GOTOWY = lambda n: n.startswith((PM, PP, 'kariera')) or n == 'grawerowanie-laserowe__przedmioty'
W = []
for s in D:
    n = s['nazwa']; k = json.load(open(S + f'dane/{n}.json'))['1440']; r = []
    for i, b in enumerate(s['braki']):
        if (n, i) in Z:
            if Z[(n, i)] is None: continue
            b = {**b, **Z[(n, i)]}
        r.append([b['waga'], czysc(b['co']), czysc(b['dowod'])])
    r += [list(x) for x in DODAJ.get(n, [])]
    h = open(S + f'html/{n}.html').read()
    if not re.search(r'name="description"', h): r.append(['warto', 'Brak opisu dla Google.', 'Tekst jest gotowy w repozytorium, trzeba go wpisać w panelu w polach Yoast.' if OPIS_GOTOWY(n) else 'Google sam wybierze fragment tekstu ze strony.'])
    if not re.search(r'property="og:image"', h): r.append(['drobne', 'Brak zdjęcia przy udostępnianiu linku.', 'Facebook i LinkedIn nie pokażą obrazka.'])
    if k['bez_alt']:
        a = k['bez_alt'] if isinstance(k['bez_alt'], int) else len(k['bez_alt']); o = k['obrazy'] if isinstance(k['obrazy'], int) else len(k['obrazy'])
        r.append(['drobne', 'Zdjęcia bez opisu dla Google i czytników ekranu.', f'{a} z {o} obrazów.'])
    r.sort(key=lambda x: ('pilne', 'warto', 'drobne').index(x[0]))
    wpis = n.startswith(BL) and '__category__' not in n and '__author__' not in n
    tyt = NAZWY.get(n) or html.unescape(k['h1'][0] if isinstance(k['h1'], list) else k['h1'])
    gr = 'Wpisy' if wpis else 'Blog: listy' if n.startswith('blog') else 'Przedmioty' if n.startswith(PP) or n.endswith('__przedmioty') else 'Materiały' if n.startswith('materialy') else 'Strony główne'
    W.append({'u': URL[n].replace(B, '/'), 't': re.sub(r'\s+', ' ', re.sub('[—–]', '-', tyt)).strip(), 'g': gr, 's': s['styl'], 'b': r})
json.dump(W, open('braki.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(W), Counter(w['s'] for w in W), Counter(b[0] for w in W for b in w['b']), 'bez uwag:', [w['t'] for w in W if not w['b']])
if '--kontrola' in sys.argv:
  T = json.dumps(W, ensure_ascii=False)
  for w in (r'Alternative', r'UCSS', r'PYTANIA', r'padir-art', r'HTML', r'rgb', r'do_kontaktu', r'blank\.gif', r'[Ll]anding', r'zrzut', r'\bpx\b', r'\bpdw\b', r'\.pdl', r'og:', r'curl', r'moich', r'[—–]', r'\bid=', r'media 2'): 
      m = [T[max(0, x.start()-70):x.end()+50] for x in re.finditer(w, T)]
      if m: print(w, len(m), m[:9])
