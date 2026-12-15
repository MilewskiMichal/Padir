#!/usr/bin/env python3
"""Pole na zdjęcie albo plik w formularzu kontaktowym (Contact Form 7, id 480).

Prośba Kariny z 15.12.2026 (uwagi do huba materiałów): tekst nad formularzem mówi
„Dołącz zdjęcie”, a formularz nie miał pola na plik. Formularz 480 stoi na wszystkich
stronach .pdw, na /kontakt/, /grawerowanie-laserowe/prezenty/ i na stronie głównej,
więc pole pojawi się wszędzie.

    python3 zalacznik.py           # próba na sucho: pokazuje zmiany, CF7 tylko je waliduje
    python3 zalacznik.py --wdroz   # zapis

Co się zmienia:
  - form: po polu „Treść zapytania” nieobowiązkowe pole pliku (do 10 MB; zdjęcia, PDF,
    pliki graficzne i ZIP). Etykieta ma styl display:block wpisany na stałe, bo arkusz
    starych stron (kontakt, prezenty, strona główna) ukrywa .form-label, a pole pliku
    nie ma podpowiedzi w środku, jak pozostałe pola.
  - mail: plik idzie do Padiru jako załącznik, a w treści maila jest jego nazwa.
  - mail_2 (autoodpowiedź) bez zmian: nadawcy nie odsyłamy jego pliku.
Serwer przyjmuje pliki co najmniej 9 MB (próba wgrania do mediów 15.12, plik usunięty),
Gmail przez WP Mail SMTP do 25 MB.
Formularza nie wysyłamy (zasada repo): wysyłkę z plikiem sprawdza Padir.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from wp import call  # noqa: E402

FORM = 480
POLE = "plik-zalacznik"
TYPY = "jpg|jpeg|png|heic|webp|pdf|ai|eps|cdr|svg|dxf|zip"
PO_LINII = '[textarea your-message class:form-input class:form-textarea placeholder "Treść zapytania"]'
NOWE_LINIE = ('<label class="form-label" style="display:block">Zdjęcie lub plik, do 10 MB (opcjonalnie)</label>\n'
              f'[file {POLE} limit:10mb filetypes:{TYPY} class:form-input class:form-file]')
W_MAILU_PO = "Treść zapytania:\n[your-message]\n"
W_MAILU = f"\nZałącznik: [{POLE}]\n"
KOPIA = os.path.join(HERE, f"backup-cf7-{FORM}-przed-zalacznikiem.json")


def nowe_wlasciwosci(p):
    form = p["form"]["content"] if isinstance(p["form"], dict) else p["form"]
    if POLE in form:
        sys.exit(f"pole {POLE} już jest w formularzu")
    if form.count(PO_LINII) != 1:
        sys.exit("PRZERYWAM: nie znalazłem w formularzu pola „Treść zapytania” w oczekiwanej postaci")
    form2 = form.replace(PO_LINII, PO_LINII + "\n" + NOWE_LINIE)
    mail = dict(p["mail"])
    if mail["body"].count(W_MAILU_PO) != 1:
        sys.exit("PRZERYWAM: treść maila nie ma oczekiwanej części „Treść zapytania”")
    mail["body"] = mail["body"].replace(W_MAILU_PO, W_MAILU_PO + W_MAILU)
    if mail.get("attachments"):
        sys.exit(f"PRZERYWAM: mail ma już załączniki: {mail['attachments']!r}")
    mail["attachments"] = f"[{POLE}]"
    return form, form2, mail


def main(na_sucho=True):
    assert not any(c in NOWE_LINIE + W_MAILU for c in "–—−"), "pauza w treści"
    st, przed = call("GET", f"/contact-form-7/v1/contact-forms/{FORM}")
    if st != 200:
        sys.exit(f"nie pobrano formularza: {st}")
    p = przed["properties"]
    form, form2, mail = nowe_wlasciwosci(p)
    print("FORMULARZ (nowe linie po „Treść zapytania”):\n" + NOWE_LINIE)
    print("\nMAIL do Padiru: załącznik", mail["attachments"], "| w treści:", W_MAILU.strip())
    body = {"form": form2, "mail": mail}
    if na_sucho:
        st2, r = call("POST", f"/contact-form-7/v1/contact-forms/{FORM}", body=body)  # bez context=save CF7 tylko waliduje
        print(f"\nwalidacja CF7: HTTP {st2}, błędy konfiguracji: {json.dumps((r or {}).get('config_errors'), ensure_ascii=False)}")
        rf = ((r or {}).get("properties") or {}).get("form", {})
        rf = rf.get("content") if isinstance(rf, dict) else rf
        print("  etykieta po sanityzacji CF7:", "zachowana" if rf and NOWE_LINIE.split("\n")[0] in rf else f"ZMIENIONA albo brak: {str(rf)[-400:]!r}")
        st3, po = call("GET", f"/contact-form-7/v1/contact-forms/{FORM}")
        print("  formularz w WordPressie bez zmian:", po["properties"] == p)
        print("\n(PRÓBA NA SUCHO, nic nie zapisano)")
        return
    if not os.path.exists(KOPIA):
        json.dump(przed, open(KOPIA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\nkopia: {os.path.basename(KOPIA)}")
    st2, r = call("POST", f"/contact-form-7/v1/contact-forms/{FORM}", body=dict(body, context="save"))
    print("zapis:", st2)
    st3, po = call("GET", f"/contact-form-7/v1/contact-forms/{FORM}")
    pp = po["properties"]
    f3 = pp["form"]["content"] if isinstance(pp["form"], dict) else pp["form"]
    print("  formularz zgodny z zamierzonym:", f3 == form2)
    print("  mail zgodny z zamierzonym:", all(pp["mail"].get(k) == v for k, v in mail.items()))
    for k in ("mail_2", "messages", "additional_settings"):
        print(f"  {k} bez zmian:", pp.get(k) == p.get(k))
    print("  błędy konfiguracji:", json.dumps(po.get("config_errors"), ensure_ascii=False))


if __name__ == "__main__":
    main(na_sucho="--wdroz" not in sys.argv)
