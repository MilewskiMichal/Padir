"""Wkleja braki.json do szablonu i zapisuje raport.html (jeden plik, otwiera się w przeglądarce)."""
import json
d = json.dumps(json.load(open('braki.json')), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
t = open('szablon.html').read(); assert t.count('/*DANE*/[]') == 1
open('raport.html', 'w').write(t.replace('/*DANE*/[]', d)); print(len(t) + len(d))
