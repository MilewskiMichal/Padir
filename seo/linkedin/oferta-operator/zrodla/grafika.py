#!/usr/bin/env python3
"""Renderuje grafikę do posta na LinkedIn: grafika.html -> ../grafika.png (1080 x 1350, 4:5)."""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("PADIR_CHROMIUM") or None)
    s = b.new_page(viewport={"width": 1080, "height": 1350})
    s.goto("file://" + os.path.join(HERE, "grafika.html"), wait_until="load")
    s.evaluate("document.fonts.ready")
    stan = s.evaluate("""() => ({fonty: [...document.fonts].filter(f => f.status === 'loaded').length,
        obrazy: [...document.images].every(i => i.naturalWidth), wysokosc: document.documentElement.scrollHeight})""")
    if stan != {"fonty": 3, "obrazy": True, "wysokosc": 1350}:
        raise SystemExit(f"grafika nie jest kompletna: {stan}")
    s.screenshot(path=os.path.join(HERE, "..", "grafika.png"))
    b.close()
print("grafika.png gotowa", stan)
